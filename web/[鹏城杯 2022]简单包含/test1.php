<?php

$path = $_POST["flag"];

if (strlen(file_get_contents('php://input')) < 800 && preg_match('/flag/', $path)) {
        echo 'nssctf waf!';
            } else {
        @include($path);
    }

?>