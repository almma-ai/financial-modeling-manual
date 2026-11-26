# DCF normalizer

Open `index.html` in a browser and drop in a DCF workbook (.xlsx, .xlsm or .xls). The page reads the stored values, maps them to standard lines, keeps five actual and five forecast years plus the valuation, and writes a JSON case with no vendor names, field codes or formulas.

The workbook is read in your browser and is not uploaded anywhere. The page loads the SheetJS library (xlsx 0.18.5) from cdnjs.

Check every mapped line against your workbook before you use the JSON.
