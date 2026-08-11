## Export fails on Windows 11 in v1.4.2

### Steps to reproduce

1. Open version 1.4.2 on Windows 11 with Node 22.
2. Choose **Export CSV** for a project with a comma in its name.
3. Click **Save**.

### Expected behavior

The app should save a CSV file.

### Actual behavior

The app shows `ExportError: invalid filename` in the console and no file is created.

Please fix this regression.
