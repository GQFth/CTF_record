<?php

error_reporting(0);
show_source("cl45s.php");

class wllm{

    public $admin;
    public $passwd;

    public function __construct(){
        echo "开始重新定义变量:\n";
        $this->admin ="user";
        $this->passwd = "123456";
    }

        public function __destruct(){
        if($this->admin === "admin" && $this->passwd === "ctf"){
            include("flag.php");
            echo $flag;
        }else{
            echo $this->admin;
            echo $this->passwd;
            echo "Just a bit more!";
        }
    }
}

echo "创建a:\n";
$a = new wllm();
echo "自己定义变量:\n";
$a->admin = "admin";
$a->passwd = "ctf";
echo serialize($a);

?>