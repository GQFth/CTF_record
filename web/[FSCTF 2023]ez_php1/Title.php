<?php
    highlight_file(__FILE__);
    error_reporting(0);
    include "globals.php";
    $a = $_GET['b'];
    $b = $_GET['a'];
    // 弱比较 a!=b 并且 md5(a)==md5(b)
    if($a!=$b&&md5($a)==md5($b))
    {
        echo "!!!";
        $c = $_POST['FL_AG'];
        if(isset($c))
        {
            if (preg_match('/^.*(flag).*$/', $ja)) {
                echo 'You are bad guy!!!';
            }
                else {
                    echo "Congratulation!!";
                    echo $hint1;
                }
        }
        else {
            echo "Please input my love FL_AG";
        }
    } else{
        die("game over!");
    }
?>
game over!