$ErrorActionPreference = 'Stop'
$reportPath = Join-Path $PSScriptRoot 'IMDb_Movie_Analyzer_Project_Report.docx'
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
try {
    $document = $word.Documents.Open($reportPath)
    $document.Repaginate()
    $headings = @('ABSTRACT','Chapter 1','Chapter 2','Chapter 3','Chapter 4','Chapter 5','Chapter 6','Chapter 7','Chapter 8','Chapter 9','Chapter 10','Chapter 11','REFERENCES / BIBLIOGRAPHY','GITHUB REPOSITORY / DEPLOYMENT LINK')
    $table = $document.Tables.Item(1)
    for ($pass = 0; $pass -lt 2; $pass++) {
        $document.Repaginate()
        for ($i = 0; $i -lt $headings.Count; $i++) {
            $range = $document.Content.Duplicate
            $find = $range.Find
            $find.ClearFormatting()
            $find.Text = $headings[$i]
            $find.MatchCase = $true
            $find.MatchWholeWord = $true
            if (-not $find.Execute()) { throw "Heading not found: $($headings[$i])" }
            # Index entries are title case, while these headings are capitals.
            $page = $range.Information(1)
            $cell = $table.Cell($i + 2, 3).Range
            $cell.End = $cell.End - 1
            $cell.Text = [string]$page
            Write-Output "$($headings[$i]): $page"
        }
    }
    $document.Fields.Update() | Out-Null
    $document.Save()
    $document.ExportAsFixedFormat((Join-Path $PSScriptRoot 'IMDb_Movie_Analyzer_Project_Report.pdf'),17)
    Write-Output "Pages: $($document.ComputeStatistics(2))"
    $document.Close(0)
} finally {
    $word.Quit()
    [Runtime.InteropServices.Marshal]::ReleaseComObject($word) | Out-Null
}
