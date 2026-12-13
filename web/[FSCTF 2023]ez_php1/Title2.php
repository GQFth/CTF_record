<?php
    highlight_file(__FILE__);
    error_reporting(0);
    class Clazz
    {
        public $a;
        public $b;
        // 反序列化后 自动调用
        public function __wakeup()
        {
            // 将文件读出来赋值给 a
            $this->a = file_get_contents("php://filter/read=convert.base64-encode/resource=g0t_f1ag.php");
        }
        // 当执行结束 或者 对象没有任何引用时 自动调用
        public function __destruct()
        {
            echo $this->b;
        }
    }
    @unserialize($_POST['data']);

?>