# HTML Report 使用说明

开发原本留在本机 Git 工作目录；此目录是已发布快照，不手工改。
从任务目录调用入口，传入绝对的 Skill 路径：

    bash "/path/to/html-report/scripts/run-release.sh" python scripts/<script>.py [参数]
    bash "/path/to/html-report/scripts/run-release.sh" node scripts/<script>.mjs [参数]

Mac 优先读取配好的本机运行环境，然后复用开发目录中现有的依赖。
其他机器可在本机独立目录安装 requirements.txt 和 package.json（浏览器导出另需 Chromium 或 Chrome），设置
REPORT_SKILL_PYTHON、REPORT_SKILL_NODE 和 REPORT_SKILL_NODE_MODULES 指定运行时；不要把依赖装到此发布目录。
GEO 从同级 html-report 读取共享抽屉和导出代码。分开放置时，可用 `--html-report-skill` 或 `HTML_REPORT_SKILL` 指定配套版本。
RELEASE.json 保存底层版本、Git 基线和包内文件 SHA-256。
