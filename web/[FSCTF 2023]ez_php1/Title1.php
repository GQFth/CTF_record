<?php
    highlight_file(__FILE__);
    error_reporting(0);

    include "globals.php";
    $FAKE_KEY = "Do you love CTF?";
    $KEY = "YES I love";
    $str = $_GET['str'];
    echo $flag;
    // 如果 str 反序列化后等于 key 那么就可以输出 hint2
    if (unserialize($str) === "$KEY")
    {
        echo "$hint2";
    }

    echo serialize("YES I love");
?>