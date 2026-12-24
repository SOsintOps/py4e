<?php

// Dicitura obbligatoria EasyReading Pro, condivisa tra footer.php (pagine
// principali) e bookfoot.php (capitoli): il logo usa un percorso assoluto
// perché bookfoot.php viene incluso anche da html3/, dove un percorso
// relativo punterebbe alla cartella sbagliata.

$easyreading_logo = rtrim($CFG->apphome, '/') . '/assets/img/easyreading-logo-it.png';

$foot = '
<p style="font-size: 0.875rem; color: #333; margin-top: 5em;">
Copyright Creative Commons Attribution 4.0 - Charles R. Severance
</p>
<p style="font-size: 0.875rem; color: #333;">
Questo sito utilizza <a href="https://www.easyreading.it" target="_blank" rel="noopener"><img src="' . $easyreading_logo . '" alt="EasyReading" style="height: 2.5em; vertical-align: middle;"></a>
</p>';

$OUTPUT->setAppFooter($foot);
