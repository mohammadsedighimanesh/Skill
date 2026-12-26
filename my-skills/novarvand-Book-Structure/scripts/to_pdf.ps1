# Updates the contents and all fields of a Word file, saves it and writes a PDF next to it.
#   powershell -ExecutionPolicy Bypass -File to_pdf.ps1 -Docx C:\full\path\Title.docx
param([Parameter(Mandatory)][string]$Docx)
$ErrorActionPreference = 'Stop'
$path = (Resolve-Path -LiteralPath $Docx).Path
$word = New-Object -ComObject Word.Application          # a separate hidden Word; open documents are not touched
try {
    $word.Visible = $false; $word.DisplayAlerts = 0
    $doc = $word.Documents.Open($path, $false, $false)
    $null = $doc.Fields.Update()
    foreach ($toc in $doc.TablesOfContents) { $toc.Update() }
    $doc.Save()
    $pdf = [IO.Path]::ChangeExtension($path, 'pdf')
    $doc.ExportAsFixedFormat($pdf, 17)
    "pages=$($doc.ComputeStatistics(2)) $pdf"
    $doc.Close($false)
} finally { $word.Quit() }
