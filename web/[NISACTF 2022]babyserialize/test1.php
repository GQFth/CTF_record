<?php
include "waf.php";

// 在 NISA 中 定义了 $fun = "show_me_flag" 和 $txw4ever

// __wakeup 是 反序列一个字符串创建 NISA 对象时 __wakeup自动调用
// 调用后检查 fun 是否为 "show_me_flag"

//  __call 是 当调用一个对象不存在或者不可访问的方式时, 自动触发
// 使得 fun = val[0]

//  __toString 当对象被当作字符串使用时, 自动触发
// 输出fun函数 并 返回 “ ”

// __invoke 当对象作为函数调用时自动触发
// checkcheck() 安全检查
// 执行任意代码

class NISA{
    public $fun="show_me_flag";
    public $txw4ever;
    public function __wakeup()
    {   
        if($this->fun=="show_me_flag"){
            hint();
        }
    }

    function __call($from,$val){
        $this->fun=$val[0];
    }

    public function __toString()
    {
        echo $this->fun;
        return " ";
    }
    public function __invoke()
    {
        checkcheck($this->txw4ever);
        @eval($this->txw4ever);
    }
}

// 创建公共变量 ext 和 x
// 在对象被反序列化时调用 $this->ext 的 nisa() 方法， 并将$this->x作为参数传递进去
class TianXiWei{
    public $ext;
    public $x;
    public function __wakeup()
    {
        $this->ext->nisa($this->x);
    }
}

// 公共变量 buang su
// __call 当访问不存在的方法 时自动调用, this -> huang -> fun 的值改为 arg[0]
// __toString 当对象作为字符串使用时自动调用, bb 赋值为 $whis->su, 返回 $bb 变量
class Ilovetxw{
    public $huang;
    public $su;

    public function __call($fun1,$arg){
        $this->huang->fun=$arg[0];
    }

    public function __toString(){
        $bb = $this->su;
        return $bb();
    }
}

// a = "TXW4EVER" fun = 'abc'
// __set 当给不存在的属性赋值时自动调用 
// $this->$name=$value 赋值
// 判断 $this->fun = "sixsixsix" 是否为真
class four{
    public $a="TXW4EVER";
    private $fun='abc';

    public function __set($name, $value)
    {
        $this->$name=$value;
        if ($this->fun = "sixsixsix"){
            strtolower($this->a);
        }
    }
}

// get传入ser
// 反序列化值
if(isset($_GET['ser'])){
    @unserialize($_GET['ser']);
}else{
    highlight_file(__FILE__);
}

//func checkcheck($data){
//  if(preg_match(......)){
//      die(something wrong);
//  }
//}

//function hint(){
//    echo ".......";
//    die();
//}
?>
