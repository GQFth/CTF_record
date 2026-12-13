<?php 
if(!isset($_GET['mode'])){ 
    highlight_file(__file__); 
    // mode=eval 获得 shell参数 默认是 phpinfo
}else if($_GET['mode'] == "eval"){ 
    $shell = isset($_GET['shell']) ? $_GET['shell'] : 'phpinfo();'; 
    // 如果长度 > 15 或者 有字符在黑名单中 或者 字母数组总数 > 8 就退出
    if(strlen($shell) > 15 | filter($shell) | checkNums($shell)) exit("hacker"); 
    // 反之我们就执行 shell 的值的命令
    eval($shell); 
} 


if(isset($_GET['file'])){ 
    # 判断 file 值 长度如果 大于 15 或者 有字符在黑名单 就退出
    if(strlen($_GET['file']) > 15 | filter($_GET['file'])) exit("hacker"); 
    # 就执行这个文件
    include $_GET['file']; 
} 


function filter($var){ 
    $banned = ["while", "for", "\$_", "include", "env", "require", "?", ":", "^", "+", "-", "%", "*", "`"]; 
    foreach($banned as $ban){ 
        if(strstr($var, $ban)) return True; 
    } 

    return False; 
} 

function checkNums($var){ 
    $alphanum = 'abcdefghijklmnopqrstuvwxyz0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'; 
    $cnt = 0; 
    for($i = 0; $i < strlen($alphanum); $i++){ 
        for($j = 0; $j < strlen($var); $j++){ 
            // 统计字母数字数量 超过 8 就直接退出
            if($var[$j] == $alphanum[$i]){ 
                $cnt += 1; 
                if($cnt > 8) return True; 
            } 
        } 
    } 
    return False; 
} 
?>
