<?php

if ( ! defined('COOKIE_SESSION') ) {
    define('COOKIE_SESSION', true);
}

if ( ! isset($CFG) ) {
    require_once __DIR__ . '/tsugi/config.php';
}

require_once __DIR__ . '/easyreading-footer-notice.php';

$OUTPUT->footer();
