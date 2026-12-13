<?php 
$s = array(
    'username'=>"this_is_secret",
    'password'=>"this_is_not_known_to_you"
);
$b = serialize($s);
echo $b;
?>