import os
# 解决 OpenMP 库冲突（必须放在 import torch 之前）
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

import torch
import breaching
import matplotlib.pyplot as plt
from torch import nn
from types import SimpleNamespace

# ======================= 模型定义 =======================
class AliceNet2(nn.Module):
    def __init__(self):
        super().__init__()
        self.conv = nn.Sequential(
            nn.Conv2d(3, 12, kernel_size=5, stride=2, padding=2),
            nn.Sigmoid(),
            nn.Conv2d(12, 12, kernel_size=5, stride=2, padding=2),
            nn.Sigmoid(),
            nn.Conv2d(12, 12, kernel_size=5, stride=1, padding=2),
            nn.Sigmoid(),
            nn.Conv2d(12, 12, kernel_size=5, stride=1, padding=2),
            nn.Sigmoid(),
        )
        self.fc = nn.Sequential(nn.Linear(768, 200))

    def forward(self, x):
        x1 = self.conv(x)
        fc_input = x1.reshape(x1.size(0), -1)
        x2 = self.fc(fc_input)
        return x2

# ======================= 辅助函数 =======================
def distribute_payload(model, cfg_data):
    return dict(parameters=list(model.parameters()),
                buffers=list(model.buffers()),
                metadata=cfg_data)

def plot_and_save(user_data, cfg, idx, setup, scale=True, save_dir='.'):
    """
    重建单张图像并保存为文件，不弹出窗口
    """
    data = user_data["data"].clone().detach()
    labels = user_data["labels"].clone().detach() if user_data["labels"] is not None else None

    if scale:
        # Min-Max 归一化到 [0,1]
        min_val = data.amin(dim=[2,3], keepdim=True)
        max_val = data.amax(dim=[2,3], keepdim=True)
        data = (data - min_val) / (max_val - min_val + 1e-8)
    else:
        dm = torch.as_tensor(cfg.mean, **setup)[None,:,None,None]
        ds = torch.as_tensor(cfg.std, **setup)[None,:,None,None]
        data = data.mul_(ds).add_(dm).clamp_(0,1)

    data = data.to(dtype=torch.float32)
    plt.figure(figsize=(4,4))
    plt.axis("off")
    plt.imshow(data[0].permute(1,2,0).cpu())
    save_path = os.path.join(save_dir, f'reconstructed_{idx:02d}.png')
    plt.savefig(save_path, bbox_inches='tight', pad_inches=0)
    plt.close()
    print(f"已保存: {save_path}")

# ======================= 主程序 =======================
if __name__ == '__main__':
    # ---------- 请修改为您的实际路径 ----------
    base_path = r"E:\ctf\ai\_CTF 2022_Alice_s challenge\Alice_s_challenge"
    # -----------------------------------------
    model_path = os.path.join(base_path, "Net.model")
    grad_dir = os.path.join(base_path, "grad")

    # 1. 加载模型
    print("加载模型...")
    model = torch.load(model_path, map_location='cpu')
    device = torch.device('cpu')

    # 2. 配置攻击 (增加迭代次数，提高重建质量)
    cfg = breaching.get_attack_config("invertinggradients", overrides=[])
    cfg.optim.max_iterations = 800   # 原为200，适当增加

    setup = dict(device=device, dtype=getattr(torch, cfg.impl.dtype))
    loss_fn = nn.CrossEntropyLoss()
    attacker = breaching.attacks.prepare_attack(model, loss_fn, cfg, setup)

    # 3. 配置数据描述 (供 plot 使用)
    _cfg = breaching.get_config(overrides=[])
    if not hasattr(_cfg, 'case'):
        _cfg.case = SimpleNamespace()
    if not hasattr(_cfg.case, 'data'):
        _cfg.case.data = SimpleNamespace()
    _cfg.case.data.shape = (3, 32, 32)
    _cfg.case.data.classes = [str(i) for i in range(200)]  # 占位，实际未使用

    server_payload = distribute_payload(model, _cfg.case.data)

    # 4. 加载所有用户梯度
    grads = []
    for i in range(25):
        grad_path = os.path.join(grad_dir, f"{i}.tensor")
        grads.append(torch.load(grad_path, map_location='cpu'))
    print(f"已加载 {len(grads)} 个梯度文件")

    # 5. 对每个梯度进行重建
    reconstructed_data_list = []
    for i in range(25):
        print(f"正在重建第 {i+1}/25 个样本...")
        metadata = dict(num_data_points=1, labels=None, local_hyperparams=None)
        shared_user_data = dict(gradients=grads[i], buffers=None, metadata=metadata)
        reconstructed, _ = attacker.reconstruct(
            [server_payload], [shared_user_data], {}, dryrun=False
        )
        reconstructed_data_list.append(reconstructed)

    # 6. 保存所有重建图像
    print("保存重建图像...")
    for i, rec_data in enumerate(reconstructed_data_list):
        plot_and_save(rec_data, _cfg.case.data, i, setup, scale=True)

    print("完成！请检查当前目录下的 reconstructed_*.png 文件，其中包含 flag。")