#!/usr/bin/osascript
-- list_alias: Show the target of a MacOS alias

on run argv
    -- Check that one argument was passed
    if (count of argv) = 1 then
        -- Check the first argument; expand it
        set alias_path to item 1 of argv
        try
            set expanded_alias_path to do shell script "echo " & quoted form of alias_path & " | xargs realpath"
        on error errorMessage number errorNumber -- Most likely, the alias file does not exist
            return "Error: " & errorMessage
        end try
        tell application "Finder" to set alias_name to POSIX path of ((original item of file (POSIX file expanded_alias_path as text)) as text)
        return "Alias of: " & alias_name
    else
        error "Usage: alias_target <alias_file>" number 1
    end if
end run
