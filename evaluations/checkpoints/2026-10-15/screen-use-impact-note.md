# Screen-use impact note

Read-only review of 235 judge's 32 CUA calls: methods were `getState`, `getApp`,
`getAXState`, `getScreenshot`, `click`, `pressKey`, and `setValue`. The three
`setValue` calls targeted file-picker `PathTextField`s for the assigned judging
folder/rubric. No type/paste/insert-text, editor-buffer entry, save, or file-write
call occurred. Tool outcomes kept the Open dialog or returned to the same
`snappy-reader.go` tab. End state was navigation only. Logs cannot establish
whether that buffer had preexisting unsaved edits; no screen/file was inspected
or changed for this audit.
