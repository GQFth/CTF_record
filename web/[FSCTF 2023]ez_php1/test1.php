<?php
    class Clazz {
        public $a;
        public $b;
    }

    $obj = new Clazz();
    $obj->b = &$obj->a;
    echo serialize($obj);
?>