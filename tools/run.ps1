# One question of the lesson (lesson.ps1 runs it: run.ps1 -Only Q01, in the week's folder).
# Programs sof\Qnn.sof and talks to the board over the USB cable (tools\link.tcl in quartus_stp): it writes the
# student's login number and the step to start from into the board, and reads the board's step and code.
# So the student only flips switches and presses KEY0; the screen moves on by itself, and the code at the end
# goes into moodle.txt by itself. The board alone knows the answers and the codes.
# progress.txt keeps the last step passed: a closed window goes on from there, never from the start.
# -Deadline (from LESSON.bat): the end of the topic - the window title counts down, and at that time the question
# stops with exit code 2 (progress saved). Exit 0 = done, 1 = a problem with the board.
# Kept ASCII so Windows PowerShell 5.1 reads it without a BOM.
param([Parameter(Mandatory = $true)][string]$Only, [string]$Deadline = "", [switch]$Review)
# -Review (lesson.ps1, for a question already done): open it again from step 1

$ErrorActionPreference = "Stop"
. (Join-Path $PSScriptRoot "common.ps1")		# run from the week's folder (lesson.ps1): questions.txt, sof\ are there
if ($env:CE_LESSON -ne "1") {		# questions open only through LESSON.bat (lesson.ps1 sets it)
	Write-Host ""
	Write-Line (U "only_lesson") Yellow
	Write-Line (U "only_lesson_en") Yellow
	exit 1
}

$qs = Read-Questions
if (-not $qs.Contains($Only)) { Write-Host "There is no $Only in tools\questions.txt." -ForegroundColor Red; exit 1 }
$q = $qs[$Only]
$dl = if ($Deadline) { [datetime]::Parse($Deadline, $null, [Globalization.DateTimeStyles]::RoundtripKind).ToLocalTime() } else { $null }
function Test-TimeUp {
	# 2026-11-28: the lesson time is only a recommendation - never stop the student (students were stopped in
	# week 6). The window title still shows the planned end.
	if (-not $dl) { return $false }
	$left = $dl - (Get-Date)
	try {
		if ($left.TotalSeconds -gt 0) { $Host.UI.RawUI.WindowTitle = "$($q.Id) - {0:hh\:mm\:ss} to the planned end" -f $left }
		else { $Host.UI.RawUI.WindowTitle = "$($q.Id) - past the planned end, keep working" }
	} catch { }
	return $false
}
$sid = Get-StudentId
$s = Get-Login $sid
$pub = Get-Pub $q.Id $s $q.NPub
$last = $q.NS - 1

$done = Get-Progress $sid $q.Id
if ($done -ge $last -and -not $Review) {
	Write-Host ""
	Write-Line (U "already") Green
	Write-Line ("$($script:Label)-$($q.Id): $(Get-SavedCode $q.Id)") Green
	exit 0
}
$from = if ($done -ge $last) { 1 } else { $done + 1 }
if (Test-TimeUp) { exit 2 }

# ---------------------------------------------------------------- program the board
$qbin = @("C:\altera_lite\25.1std\quartus\bin64", "C:\altera_standard\25.1std\quartus\bin64", "C:\intelFPGA_lite\25.1std\quartus\bin64",
          "C:\intelFPGA_lite\24.1std\quartus\bin64", "C:\intelFPGA_lite\23.1std\quartus\bin64") |
	Where-Object { Test-Path (Join-Path $_ "quartus_pgm.exe") } | Select-Object -First 1
$sof = Join-Path (Get-Location) "sof\$($q.Id).sof"
if (-not $qbin) { Write-Host "  Quartus Prime Lite (MAX 10 support) not found under C:\altera_lite or C:\altera_standard." -ForegroundColor Red; exit 1 }
Get-Process quartus_stp -ErrorAction SilentlyContinue | Stop-Process -Force		# an old link from a closed window
Write-Host ""
Write-Line (U "prep")
$ErrorActionPreference = "Continue"
& (Join-Path $qbin "quartus_pgm.exe") -c USB-Blaster -m JTAG -o "p;$sof" > program.log 2>&1
if ($LASTEXITCODE -ne 0) {		# jtagd may still be starting: once more
	& (Join-Path $qbin "jtagconfig.exe") > $null 2>&1
	& (Join-Path $qbin "quartus_pgm.exe") -c USB-Blaster -m JTAG -o "p;$sof" > program.log 2>&1
}
$okPgm = ($LASTEXITCODE -eq 0)
$ErrorActionPreference = "Stop"
if (-not $okPgm) {
	Write-Line (U "board_fail") Red
	Write-Line (U "board_fail_en") Red
	exit 1
}

# ---------------------------------------------------------------- the link: login + start step in, step + code out
$state = Join-Path (Get-Location) "link_state.txt"	# the link writes the board's state here (see link.tcl)
# a new link resets the board and puts it at step $k (the start, a resume, or a step the student goes back to)
function Start-Link($k) {
	Remove-Item $state -ErrorAction SilentlyContinue
	$psi = New-Object System.Diagnostics.ProcessStartInfo
	$psi.FileName = Join-Path $qbin "quartus_stp.exe"
	$psi.Arguments = "-t `"$(Join-Path $PSScriptRoot 'link.tcl')`" $('{0:X4}' -f ((1 -shl 13) -bor ($k -shl 10) -bor $s)) `"$state`""
	$psi.UseShellExecute = $false
	$psi.CreateNoWindow = $true
	return [System.Diagnostics.Process]::Start($psi)
}
$link = Start-Link $from
# the arrow keys: left = back one step, right = the next step, also one not solved yet (skipping a part).
# The code for Moodle still comes only when the board passes the LAST step, so the last step cannot be skipped.
function Get-NavKey {
	try {
		while ([Console]::KeyAvailable) {
			$key = [Console]::ReadKey($true)
			if ($key.Key -eq "LeftArrow") { return -1 }
			if ($key.Key -eq "RightArrow") { return 1 }
			if ($key.Key -eq "DownArrow") { return 10 }		# the next question (even if this one is not finished)
			if ($key.Key -eq "UpArrow") { return -10 }		# the previous question
		}
	} catch { }
	return 0
}

function Show-Step($k) {
	Clear-Host
	Write-Host ""
	Write-Line "$($q.Id)" Cyan
	Write-Line ("$($q.Title)     " + ((U "step_head") -f $k, $last)) Cyan
	Write-Host ""
	# only the data THIS step needs: the student's own text (statement, expression, story...) appears where the step
	# has an "@P" line, and nowhere else (gen.py puts "@P" into every step that uses it)
	$mine = if ($q.P.ContainsKey($pub)) { @($q.P[$pub]) } else { @() }
	$lines = @($q.S[$k])
	if ($lines -contains "@Q") {
		# 2026-12-03: three blocks, physically apart (student feedback: given, question and answer were mixed):
		#   @G given (white, with the B lines) - @Q the question (yellow) - @A how to answer (green, with the footer)
		#   - @H hint (gray, last). Lines before the first mark belong to the given.
		$sec = @{ G = @(); Q = @(); A = @(); H = @() }; $cur = "G"
		foreach ($l in $lines) {
			if ($l -match '^@([GQAH])$') { $cur = $Matches[1]; continue }
			if ($l -eq "@P") { $sec[$cur] += $mine } else { $sec[$cur] += $l }
		}
		Write-Section (U "sec_given") White
		$q.B | ForEach-Object { Write-Line $_ White }
		$sec.G | ForEach-Object { Write-Line $_ White }
		Write-Host ""
		Write-Section (U "sec_ask") Yellow
		$sec.Q | ForEach-Object { Write-Line $_ Yellow }
		Write-Host ""
		Write-Section (U "sec_answer") Green
		$sec.A | ForEach-Object { Write-Line $_ Green }
		Write-Line (U "foot") Green
		Write-Line (U "foot_en") Green
		if ($sec.H.Count) { Write-Host ""; $sec.H | ForEach-Object { Write-Line $_ DarkCyan } }
	} else {
		$q.B | ForEach-Object { Write-Line $_ White }	# the data of the question: bright white, never faint gray
		Write-Host ""
		foreach ($l in $lines) {
			if ($l -eq "@P") { $mine | ForEach-Object { Write-Line $_ White } } else { Write-Line $l Yellow }
		}
		Write-Host ""
		Write-Line (U "foot") Green
		Write-Line (U "foot_en") Green
	}
	Write-Line (U "bits_en") White			# the screens write switch positions as bits
	if ($dl) { Write-Line ((U "topic_end") -f ('{0:HH:mm}' -f $dl)) DarkGray }
	Write-Line (U "nav") DarkGray
	if ($env:CE_LESSON) { Write-Line (U "nav_q") DarkGray }
}

try {
	$cur = 0
	$prev = ""
	$t0 = Get-Date
	while ($true) {
		Start-Sleep -Milliseconds 200
		if (Test-TimeUp) {
			Write-Host ""
			Write-Line (U "timeup") Yellow
			exit 2
		}
		$line = $null
		try { $line = ([IO.File]::ReadAllText($state)).Trim() } catch { }
		if ($link.HasExited -or ($line -like "X*")) {
			Write-Host ""
			Write-Line (U "link_stop") Red
			if ($line -like "X *") { Write-Host "  ($($line.Substring(2)))" -ForegroundColor DarkGray }
			exit 1
		}
		$nav = Get-NavKey
		if ([Math]::Abs($nav) -eq 10 -and $env:CE_LESSON) {	# another question: the lesson (lesson.ps1) opens it
			Write-Host ""
			Write-Line (U $(if ($nav -gt 0) { "q_next" } else { "q_prev" })) Cyan
			exit $(if ($nav -gt 0) { 3 } else { 4 })
		}
		if ([Math]::Abs($nav) -eq 1 -and $cur -gt 0) {		# go to another step: a new link puts the board there
			$reach = $last				# any step up to the last one (skipping is allowed)
			$want = [Math]::Max(1, [Math]::Min($reach, $cur + $nav))
			if ($want -ne $cur) {
				if (-not $link.HasExited) { $link.Kill(); $link.WaitForExit() }
				Write-Host ""
				Write-Line ((U "nav_go") -f $want) Cyan
				$link = Start-Link $want
				$from = $want; $cur = 0; $prev = ""; $t0 = Get-Date
				continue
			}
		}
		if ($cur -eq 0 -and ((Get-Date) - $t0).TotalSeconds -gt 40) {
			Write-Line (U "no_answer") Red
			exit 1
		}
		if (-not $line -or $line -eq $prev) { continue }
		$prev = $line
		if ($line -notmatch '^P\s+([0-9A-Fa-f]+)') { continue }
		$v = [Convert]::ToInt32($Matches[1], 16)
		$fin = ($v -shr 19) -band 1
		$step = ($v -shr 16) -band 7
		if ($cur -eq 0) {
			if ($step -lt $from) { continue }		# the board is still starting
			$cur = $step; Show-Step $cur; continue
		}
		while ($cur -lt $step) {			# a step passed on the board
			Save-Progress $sid $q.Id $cur
			Write-Host ""
			Write-Line (U "pass") Green
			Start-Sleep -Milliseconds 1500
			$cur++
			Show-Step $cur
		}
		if ($fin) {
			$code = '{0:X4}' -f ($v -band 0xFFFF)
			Save-Progress $sid $q.Id $last
			Save-MoodleCode $sid $q.Id $code
			Write-Host ""
			Write-Line (U "done") Green
			Write-Line ((U "done_en") -f $q.Id, $code, $script:Label) Green
			exit 0
		}
	}
} finally {
	if (-not $link.HasExited) { $link.Kill() }
}
