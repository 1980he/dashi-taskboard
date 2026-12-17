' 開機自起：以隱藏視窗（style 0）啟動 pythonw 無頭服務
' 由 shell:startup 呼叫；pythonw 本身無主控台，雙重無窗
CreateObject("WScript.Shell").Run """C:\Users\hepha\AppData\Local\Python\pythoncore-3.14-64\pythonw.exe"" ""D:\github\dashi-tw\settings-sample\serve_hidden.py""", 0, False