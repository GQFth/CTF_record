<?php

// header("Content-type:text/html;charset=utf-8");
// error_reporting(0);
// show_source("class.php");

class HaHaHa{

    public $admin;
    public $passwd;

    // new 的时候自动调用
    public function __construct(){
        $this->admin = "admin";
        $this->passwd = "wllm";
    }

    public function __wakeup(){
        $this->passwd = sha1($this->passwd);
    }

    // 被销毁时自动调用
    public function __destruct(){
        if($this->admin === "admin" && $this->passwd === "wllm"){
            // include("flag.php");    // 1
            // echo $flag;
        }else{
            echo $this->passwd;
            echo "No wake up";
        }
    }
}

// $Letmeseesee = $_GET['p'];
// unserialize($Letmeseesee);

$a = new HaHaHa();
echo serialize($a);

?>