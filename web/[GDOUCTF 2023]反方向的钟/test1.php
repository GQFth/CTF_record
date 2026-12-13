<?php
error_reporting(0);
highlight_file(__FILE__);
// flag.php
class teacher{
    public $name;
    public $rank;
    private $salary;
    public function __construct($name,$rank,$salary = 10000){
    // function __construct 当 new 对象时自动执行
        $this->name = $name;
        $this->rank = $rank;
        $this->salary = $salary;
    }
}

class classroom{
    public $name;   // 班级名
    public $leader; // 
    public function __construct($name,$leader){
        // 自动读取参数
        $this->name = $name;
        $this->leader = $leader;
    }
    // 创建函数 hahaha
    public function hahaha(){
        // 如果 name 变量值, leader 中的 name 和 rank 值 符合 返回真
        if($this->name != 'one class' or $this->leader->name != 'ing' or $this->leader->rank !='department'){
            return False;
        }
        else{
            return True;
        }
    }
}

class school{
    public $department;
    public $headmaster;
    // 存储值到 变量
    public function __construct($department,$ceo){
        $this->department = $department;
        $this->headmaster = $ceo;
    }
    public function IPO(){
        // 变量 headmaster 值 符合
        if($this->headmaster == 'ong'){
            echo "Pretty Good ! Ctfer!\n";
            // 比如我们传入 a=SplFileObject&b=flag.php, 我们执行的命令就是 new SplFileObject('flag.php');
            echo new $_POST['a']($_POST['b']);
        }
    }
    // 反序列时自动触发
    public function __wakeup(){
        // 调用 hahaha 函数
        if($this->department->hahaha()) {
            // 为真就调用 IPO 函数
            $this->IPO();
        }
    }
}

// get 传入
if(isset($_GET['d'])){
    // 传入 d = ? 然后 base64 解码后反序列化
    unserialize(base64_decode($_GET['d']));
}
?>
