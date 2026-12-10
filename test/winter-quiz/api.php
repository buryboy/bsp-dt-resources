<?php
/* BSP Winter Quiz — results collector.
   Stores ONLY class labels (e.g. "9B") and their round scores. No pupil data.
   Data lives in ./data/results.json (blocked from the web by data/.htaccess).
   Change HOST_PIN before the day. */
const HOST_PIN = '0000';
const MAX_ROUNDS = 7;

header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');

$dir  = __DIR__ . '/data';
$file = $dir . '/results-2026-12-11.json'; // fresh file for the day: earlier test scores are not carried over
if (!is_dir($dir)) { @mkdir($dir, 0750, true); }
if (!file_exists($dir . '/.htaccess')) { @file_put_contents($dir . '/.htaccess', "Require all denied\nDeny from all\n"); }

function out($a, $code = 200) { http_response_code($code); echo json_encode($a); exit; }
function pin_ok() {
  $p = $_SERVER['HTTP_X_HOST_PIN'] ?? ($_GET['pin'] ?? '');
  return is_string($p) && hash_equals(HOST_PIN, $p);
}
function with_data($file, callable $fn) {
  $fh = fopen($file, 'c+');
  if (!$fh) out(['ok' => false, 'error' => 'storage'], 500);
  flock($fh, LOCK_EX);
  $raw = stream_get_contents($fh);
  $data = json_decode($raw ?: '{}', true);
  if (!is_array($data)) $data = [];
  $res = $fn($data);
  if ($res['write'] ?? false) {
    ftruncate($fh, 0); rewind($fh);
    fwrite($fh, json_encode($res['data']));
    fflush($fh);
  }
  flock($fh, LOCK_UN); fclose($fh);
  return $res['data'];
}

$action = $_GET['action'] ?? '';

if ($action === 'time') {
  out(['now' => (int) round(microtime(true) * 1000)]);
}

$stateFile = $dir . '/state.json';
if ($action === 'state') {
  $st = @json_decode(@file_get_contents($stateFile) ?: '{}', true);
  out(['start' => $st['start'] ?? null]);
}
if ($action === 'start' && $_SERVER['REQUEST_METHOD'] === 'POST') {
  if (!pin_ok()) out(['ok' => false, 'error' => 'pin'], 403);
  $start = (int) round(microtime(true) * 1000) + 20000;
  file_put_contents($stateFile, json_encode(['start' => $start]), LOCK_EX);
  out(['ok' => true, 'start' => $start]);
}

if ($action === 'submit' && $_SERVER['REQUEST_METHOD'] === 'POST') {
  $in = json_decode(file_get_contents('php://input'), true);
  if (!is_array($in)) out(['ok' => false, 'error' => 'bad json'], 400);
  $cls = strtoupper(preg_replace('/[^A-Za-z0-9]/', '', (string) ($in['cls'] ?? '')));
  $cls = trim(substr($cls, 0, 12));
  $round = (int) ($in['round'] ?? 0);
  $marks = $in['marks'] ?? [];
  if ($cls === '' || $round < 1 || $round > MAX_ROUNDS || !is_array($marks) || count($marks) !== 9)
    out(['ok' => false, 'error' => 'invalid'], 400);
  $marks = array_map(fn($m) => $m ? 1 : 0, $marks);
  $correct = array_sum($marks);
  $bonus = $correct === 9 ? 3 : 0;
  with_data($file, function ($d) use ($cls, $round, $marks, $correct, $bonus) {
    if (!isset($d[$cls]) && count($d) >= 200) return ['data' => $d];
    if (isset($d[$cls][$round]) && ($d[$cls][$round]['c'] ?? 0) > $correct) return ['data' => $d]; // keep the better score if a room sends twice
    $d[$cls][$round] = ['c' => $correct, 'b' => $bonus, 's' => $correct + $bonus, 'm' => $marks, 'at' => time()];
    return ['data' => $d, 'write' => true];
  });
  out(['ok' => true]);
}

if ($action === 'board') {
  $d = with_data($file, fn($d) => ['data' => $d]);
  $rows = [];
  foreach ($d as $cls => $rs) { $t = 0; foreach ($rs as $v) $t += (int) ($v['s'] ?? 0); $rows[] = ['cls' => (string) $cls, 't' => $t]; }
  usort($rows, fn($a, $b) => $b['t'] <=> $a['t'] ?: strnatcmp($a['cls'], $b['cls']));
  out(['ok' => true, 'rows' => $rows]);
}

if ($action === 'results') {
  if (!pin_ok()) out(['ok' => false, 'error' => 'pin'], 403);
  $d = with_data($file, fn($d) => ['data' => $d]);
  out(['ok' => true, 'classes' => (object) $d, 'now' => time()]);
}

if ($action === 'reset' && $_SERVER['REQUEST_METHOD'] === 'POST') {
  if (!pin_ok()) out(['ok' => false, 'error' => 'pin'], 403);
  with_data($file, fn($d) => ['data' => [], 'write' => true]);
  @unlink($stateFile);
  out(['ok' => true]);
}

out(['ok' => false, 'error' => 'unknown action'], 404);
