# 华为交换机与路由器典型组网配置指南
[三层交换机与路由器对接上网配置示例 - S300, S500, S2700, S3700, S5700, S6700, S7700, S7900, S9700系列交换机 典型配置案例（V200） - 华为](https://support.huawei.com/enterprise/zh/doc/EDOC1000069491/43b427f7)

## 一、配置思路

本拓扑采用如下思路进行网络部署：

1. **内网三层网关部署**：配置核心/汇聚交换机作为终端用户的网关，通过 `VLANIF` 接口实现不同 VLAN 间跨网段用户的互访。
    
2. **动态地址分配**：配置交换机作为 DHCP 服务器（基于接口地址池），为不同 VLAN 内的终端自动分配 IP 地址及 DNS。
    
3. **外网路由与 NAT 转换**：
    
    - 交换机配置指向路由器的缺省路由。
        
    - 路由器配置连接公网的缺省路由，以及指向交换机内网网段的回程路由。
        
    - 路由器启用 Easy-IP / NAT 出向转换，实现私网地址到公网地址的映射，保障内网终端访问互联网。
        

## 二、详细操作步骤

### 1. 配置交换机（Switch）

#### （1）创建业务 VLAN 并配置用户接入端口与网关

```
system-view
[HUAWEI] sysname Switch

# 批量创建业务 VLAN 2 和 VLAN 3
[Switch] vlan batch 2 3

# 配置连接 PC1 的接口（GE0/0/2）加入 VLAN 2
[Switch] interface gigabitethernet 0/0/2
[Switch-GigabitEthernet0/0/2] port link-type access
[Switch-GigabitEthernet0/0/2] port default vlan 2
[Switch-GigabitEthernet0/0/2] quit

# 配置连接 PC2 的接口（GE0/0/3）加入 VLAN 3
[Switch] interface gigabitethernet 0/0/3
[Switch-GigabitEthernet0/0/3] port link-type access
[Switch-GigabitEthernet0/0/3] port default vlan 3
[Switch-GigabitEthernet0/0/3] quit

# 配置 VLAN 2 的三层网关 IP
[Switch] interface vlanif 2
[Switch-Vlanif2] ip address 192.168.1.1 24
[Switch-Vlanif2] quit

# 配置 VLAN 3 的三层网关 IP
[Switch] interface vlanif 3
[Switch-Vlanif3] ip address 192.168.2.1 24
[Switch-Vlanif3] quit
```

#### （2）配置与路由器互联的互联链路与接口

```
# 创建用于设备互联的 VLAN 100
[Switch] vlan batch 100

# 配置上行连接路由器的物理接口（GE0/0/1）
[Switch] interface gigabitethernet 0/0/1
[Switch-GigabitEthernet0/0/1] port link-type access
[Switch-GigabitEthernet0/0/1] port default vlan 100
[Switch-GigabitEthernet0/0/1] quit

# 配置互联网段 IP 地址
[Switch] interface vlanif 100
[Switch-Vlanif100] ip address 192.168.100.2 24
[Switch-Vlanif100] quit
```

#### （3）配置上行缺省路由

```
# 配置缺省路由，下一跳指向路由器的内网互联接口 IP（192.168.100.1）
[Switch] ip route-static 0.0.0.0 0.0.0.0 192.168.100.1
```

#### （4）启用并配置 DHCP 接口地址池

```
# 全局开启 DHCP 服务
[Switch] dhcp enable

# 在 VLANIF 2 上启用接口地址池并配置 DNS
[Switch] interface vlanif 2
[Switch-Vlanif2] dhcp select interface
[Switch-Vlanif2] dhcp server dns-list 114.114.114.114 223.5.5.5
[Switch-Vlanif2] quit

# 在 VLANIF 3 上启用接口地址池并配置 DNS
[Switch] interface vlanif 3
[Switch-Vlanif3] dhcp select interface
[Switch-Vlanif3] dhcp server dns-list 114.114.114.114 223.5.5.5
[Switch-Vlanif3] quit
```

### 2. 配置路由器（Router）

#### （1）配置连接交换机与外网的物理接口 IP

```
system-view
[Huawei] sysname Router

# 配置内网连接交换机的接口 IP
[Router] interface gigabitethernet 0/0/1
[Router-GigabitEthernet0/0/1] ip address 192.168.100.1 255.255.255.0
[Router-GigabitEthernet0/0/1] quit

# 配置连接外网 ISP 的公网接口 IP
[Router] interface gigabitethernet 0/0/2
[Router-GigabitEthernet0/0/2] ip address 203.0.113.2 255.255.255.0
[Router-GigabitEthernet0/0/2] quit
```

#### （2）配置出向缺省路由与内网回程路由

```
# 配置出口静态缺省路由，下一跳指向运营商网关 IP
[Router] ip route-static 0.0.0.0 0.0.0.0 203.0.113.1

# 配置汇聚回程路由，下一跳指向交换机的互联接口 IP
[Router] ip route-static 192.168.0.0 255.255.0.0 192.168.100.2
```

#### （3）配置 ACL 与出方向 NAT 转换

```
# 配置基本 ACL 2001，定义允许做 NAT 转换的内网源地址范围
[Router] acl number 2001
[Router-acl-basic-2001] rule 5 permit source 192.168.0.0 0.0.255.255
[Router-acl-basic-2001] quit

# 在外网出口接口下启用 NAT Outbound（Easy IP 模式）
[Router] interface gigabitethernet 0/0/2
[Router-GigabitEthernet0/0/2] nat outbound 2001
[Router-GigabitEthernet0/0/2] quit
```

## 三、连通性验证

1. **终端参数验证**：
    
    - PC1 配置或自动获取 IP：`192.168.1.x/24`，网关为 `192.168.1.1`。
        
    - PC2 配置或自动获取 IP：`192.168.2.x/24`，网关为 `192.168.2.1`。
        
    - 外网测试服务器/PC 配置 IP：`203.0.113.1/24`，网关为 `203.0.113.2`。
        
2. **连通性测试**：
    
    - 在 PC1 上执行 `ping 192.168.2.2`，验证不同 VLAN 间的三层跨网段路由正常。
        
    - 在 PC1 和 PC2 上执行 `ping 203.0.113.1`，验证 NAT 转换与外网链路正常通畅。
        

## 四、设备完整配置文件

### 1. Switch（交换机配置）

```
sysname Switch
#
vlan batch 2 to 3 100
#
dhcp enable
#
interface Vlanif2
 ip address 192.168.1.1 255.255.255.0
 dhcp select interface
 dhcp server dns-list 114.114.114.114 223.5.5.5
#
interface Vlanif3
 ip address 192.168.2.1 255.255.255.0
 dhcp select interface
 dhcp server dns-list 114.114.114.114 223.5.5.5
#
interface Vlanif100
 ip address 192.168.100.2 255.255.255.0
#
interface GigabitEthernet0/0/1
 port link-type access
 port default vlan 100
#
interface GigabitEthernet0/0/2
 port link-type access
 port default vlan 2
#
interface GigabitEthernet0/0/3
 port link-type access
 port default vlan 3
#
ip route-static 0.0.0.0 0.0.0.0 192.168.100.1
#
return
```

### 2. Router（路由器配置）

```
sysname Router
#
acl number 2001
 rule 5 permit source 192.168.0.0 0.0.255.255
#
interface GigabitEthernet0/0/1
 ip address 192.168.100.1 255.255.255.0
#
interface GigabitEthernet0/0/2
 ip address 203.0.113.2 255.255.255.0
 nat outbound 2001
#
ip route-static 0.0.0.0 0.0.0.0 203.0.113.1
ip route-static 192.168.0.0 255.255.0.0 192.168.100.2
#
return
```