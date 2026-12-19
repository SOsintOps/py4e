<?php

if ( ! defined('COOKIE_SESSION') ) {
    define('COOKIE_SESSION', true);
}

if ( ! isset($CFG) ) {
    require_once __DIR__ . '/tsugi/config.php';
}

$foot = '
<p style="font-size: 0.875rem; color: #333; margin-top: 5em;">
Copyright Creative Commons Attribution 4.0 - Charles R. Severance
</p>
<p style="font-size: 0.875rem; color: #333;">
Questo sito utilizza <a href="https://www.easyreading.it" target="_blank" rel="noopener"><img src="assets/img/easyreading-logo-it.png" alt="EasyReading" style="height: 2.5em; vertical-align: middle;"></a>
</p>';

$OUTPUT->setAppFooter($foot);
$OUTPUT->footer();
