<?php

class entrance
{
    public $start;
    // 创建对象 自动调用
    function __construct($start)
    {
        $this->start = $start;
    }
    // __destruct 当反序列化结束后对象销毁时 触发 __destruct 
    function __destruct()
    {
        // 调用 helloworld 函数
        $this->start->helloworld();
    }
}

class springboard
{
    public $middle;
    // __call 当调用不存在的方法时 触发
    function __call($name, $arguments)
    {
        echo $this->middle->hs;
    }
}

class evil
{
    public $end;

    function __construct($end)
    {
        $this->end = $end;
    }
    // __get 当访问不存在的属性的时候自动调用
    function __get($Attribute)
    {
        eval($this->end);
    }
}

// get 传入参数
if(isset($_GET['serialize'])) {
    // 反序列化
    unserialize($_GET['serialize']);
} else {
    highlight_file(__FILE__);
}