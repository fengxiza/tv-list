@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo 电视直播列表服务启动中...
echo 本机地址: http://192.168.1.97:8000/live.m3u
echo 这个窗口不要关，关了电视就读不到了。
echo.
"C:\Users\Administrator\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe" -m http.server 8000
pause
