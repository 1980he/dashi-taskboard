# dashi-taskboard 繁體化專案字典（人讀版）

- 萃取來源：`dashi-pre-i18n`（簡體版）vs `dashi-work`（繁體版），無 s2twp 全庫掃描
- 變更檔案數：**37**；差異行對：**705**；映射條目：**473**
- 新增含中文行：**0**；刪除含中文行：**0**
- `用途猜測` 是啟發式（給人審這串是給人看還是給機器比），非判準

## 對照表（繁 → 出現次數）

| # | 簡體串 | 繁體串 | 次數 | 首例檔案:行 | 用途猜測 |
|---|--------|--------|------|-------------|----------|
| 1 | `议题` | `議題` | 49 | server/app.mjs:2505 | ui-string? |
| 2 | `务` | `務` | 47 | integrations/deepseek-harness/client.js:82 | ui-string? |
| 3 | `当` | `當` | 42 | server/app.mjs:2505 | ui-string? |
| 4 | `项目` | `專案` | 42 | server/app.mjs:2903 | ui-string? |
| 5 | `动` | `動` | 40 | server/app.mjs:2946 | ui-string? |
| 6 | `请` | `請` | 34 | server/app.mjs:2012 | ui-string? |
| 7 | `后` | `後` | 31 | server/jira-integration.mjs:450 | ui-string? |
| 8 | `删` | `刪` | 30 | server/app.mjs:2356 | ui-string? |
| 9 | `无` | `無` | 28 | server/jira-config.mjs:26 | code/logic |
| 10 | `为` | `為` | 27 | server/jira-config.mjs:53 | ui-string? |
| 11 | `没` | `沒` | 27 | server/jira-integration.mjs:379 | ui-string? |
| 12 | `读` | `讀` | 26 | shared/taskboard-automation.mjs:102 | prose? |
| 13 | `对话` | `對話` | 24 | web/src/App.tsx:1860 | code/logic |
| 14 | `状态` | `狀態` | 22 | server/jira-integration.mjs:193 | ui-string? |
| 15 | `归档` | `歸檔` | 20 | shared/taskboard-automation.mjs:111 | prose? |
| 16 | `试` | `試` | 20 | shared/taskboard-automation.mjs:112 | prose? |
| 17 | `须` | `須` | 20 | server/jira-config.mjs:19 | ui-string? |
| 18 | `个` | `個` | 19 | server/jira-config.mjs:53 | ui-string? |
| 19 | `添加` | `新增` | 19 | web/src/App.tsx:3064 | ui-string? |
| 20 | `保` | `儲` | 18 | shared/taskboard-automation.mjs:107 | prose? |
| 21 | `处` | `處` | 18 | server/project-summary.mjs:10 | ui-string? |
| 22 | `显` | `顯` | 18 | shared/taskboard-automation.mjs:111 | prose? |
| 23 | `复制` | `複製` | 17 | web/src/App.tsx:2988 | ui-string? |
| 24 | `执` | `執` | 17 | shared/taskboard-automation.mjs:102 | prose? |
| 25 | `时` | `時` | 17 | server/jira-integration.mjs:184 | ui-string? |
| 26 | `认领` | `認領` | 17 | shared/taskboard-automation.mjs:110 | prose? |
| 27 | `评论` | `評論` | 17 | shared/task-records.mjs:6 | code/logic |
| 28 | `打开` | `開啟` | 16 | shared/taskboard-automation.mjs:100 | prose? |
| 29 | `级` | `順序` | 16 | server/jira-integration.mjs:379 | ui-string? |
| 30 | `设置` | `設定` | 16 | web/src/App.tsx:3519 | ui-string? |
| 31 | `轮` | `輪` | 16 | shared/taskboard-automation.mjs:100 | prose? |
| 32 | `写` | `寫` | 15 | server/jira-integration.mjs:197 | code/logic |
| 33 | `败` | `敗` | 15 | server/app.mjs:2946 | ui-string? |
| 34 | `优` | `優` | 14 | web/src/components/DashboardView.tsx:803 | ui-string? |
| 35 | `标签` | `標籤` | 14 | server/app.mjs:2356 | ui-string? |
| 36 | `确认` | `確認` | 14 | server/project-summary.mjs:11 | ui-string? |
| 37 | `复` | `復` | 13 | server/app.mjs:3023 | code/logic |
| 38 | `暂` | `暫` | 13 | shared/taskboard-automation.mjs:100 | prose? |
| 39 | `进` | `進` | 13 | server/project-summary.mjs:42 | ui-string? |
| 40 | `运` | `執` | 12 | shared/taskboard-automation.mjs:103 | prose? |
| 41 | `变` | `變` | 11 | shared/taskboard-automation.mjs:112 | prose? |
| 42 | `开` | `開` | 11 | server/jira-integration.mjs:472 | ui-string? |
| 43 | `户` | `者` | 11 | server/app.mjs:411 | code/logic |
| 44 | `绑定` | `繫結` | 11 | shared/taskboard-automation.mjs:109 | prose? |
| 45 | `结` | `結` | 11 | shared/taskboard-automation.mjs:100 | prose? |
| 46 | `项` | `項` | 11 | server/jira-config.mjs:68 | code/logic |
| 47 | `动认领` | `動認領` | 10 | shared/taskboard-automation.mjs:92 | code/logic |
| 48 | `会话` | `會話` | 9 | shared/taskboard-automation.mjs:101 | prose? |
| 49 | `复` | `複` | 9 | shared/taskboard-automation.mjs:113 | prose? |
| 50 | `并` | `並` | 9 | shared/taskboard-automation.mjs:100 | prose? |
| 51 | `径` | `徑` | 9 | shared/taskboard-automation.mjs:110 | prose? |
| 52 | `筛选` | `篩選` | 9 | web/src/App.tsx:3891 | ui-string? |
| 53 | `额` | `額` | 9 | web/src/components/ProjectAutomationMenu.tsx:97 | ui-string? |
| 54 | `于` | `於` | 8 | shared/taskboard-automation.mjs:100 | prose? |
| 55 | `强` | `強` | 8 | web/src/components/AiChat.tsx:3234 | ui-string? |
| 56 | `确` | `確` | 8 | shared/taskboard-automation.mjs:113 | prose? |
| 57 | `补` | `補` | 8 | web/src/components/AiChat.tsx:2370 | ui-string? |
| 58 | `调用` | `呼叫` | 8 | server/project-summary.mjs:42 | ui-string? |
| 59 | `连接` | `連線` | 8 | server/jira-integration.mjs:184 | ui-string? |
| 60 | `传` | `傳` | 7 | shared/taskboard-automation.mjs:111 | prose? |
| 61 | `图` | `圖` | 7 | web/src/App.tsx:3611 | ui-string? |
| 62 | `地` | `機使` | 7 | server/app.mjs:411 | code/logic |
| 63 | `将` | `將` | 7 | server/jira-integration.mjs:343 | ui-string? |
| 64 | `碍` | `礙` | 7 | server/project-summary.mjs:12 | ui-string? |
| 65 | `该议题` | `該議題` | 7 | web/src/App.tsx:2650 | ui-string? |
| 66 | `负责` | `負責` | 7 | web/src/components/IssueListView.tsx:150 | ui-string? |
| 67 | `远程项目` | `遠端專案` | 7 | shared/taskboard-automation.mjs:107 | prose? |
| 68 | `选择` | `選擇` | 7 | server/jira-integration.mjs:351 | ui-string? |
| 69 | `与` | `與` | 6 | shared/taskboard-automation.mjs:110 | prose? |
| 70 | `关闭` | `關閉` | 6 | integrations/deepseek-harness/client.js:103 | ui-string? |
| 71 | `发` | `傳` | 6 | shared/taskboard-automation.mjs:113 | prose? |
| 72 | `字段` | `欄位` | 6 | server/jira-config.mjs:107 | code/logic |
| 73 | `将议题` | `將議題` | 6 | shared/taskboard-automation.mjs:109 | prose? |
| 74 | `文件` | `檔案` | 6 | server/jira-config.mjs:107 | code/logic |
| 75 | `机` | `機` | 6 | shared/taskboard-automation.mjs:107 | prose? |
| 76 | `码` | `碼` | 6 | server/jira-config.mjs:59 | ui-string? |
| 77 | `称` | `稱` | 6 | server/jira-config.mjs:79 | ui-string? |
| 78 | `范围` | `範圍` | 6 | server/app.mjs:3004 | code/logic |
| 79 | `视图` | `檢視` | 6 | web/src/App.tsx:3580 | ui-string? |
| 80 | `记录` | `記錄` | 6 | shared/taskboard-automation.mjs:101 | prose? |
| 81 | `这` | `這` | 6 | shared/taskboard-automation.mjs:109 | prose? |
| 82 | `键` | `鍵` | 6 | web/src/components/InlineMediaComposer.tsx:348 | ui-string? |
| 83 | `个议题` | `個議題` | 5 | web/src/App.tsx:4111 | ui-string? |
| 84 | `仅` | `僅` | 5 | server/app.mjs:2012 | ui-string? |
| 85 | `仅当` | `僅當` | 5 | shared/taskboard-automation.mjs:112 | prose? |
| 86 | `办` | `辦` | 5 | server/project-summary.mjs:9 | ui-string? |
| 87 | `发` | `發` | 5 | server/jira-integration.mjs:197 | code/logic |
| 88 | `开发` | `開發` | 5 | shared/taskboard-automation.mjs:113 | prose? |
| 89 | `断` | `斷` | 5 | shared/taskboard-automation.mjs:102 | prose? |
| 90 | `机当` | `機當` | 5 | shared/taskboard-automation.mjs:107 | prose? |
| 91 | `来` | `來` | 5 | web/src/components/AiChat.tsx:2370 | ui-string? |
| 92 | `标` | `標` | 5 | shared/taskboard-automation.mjs:109 | prose? |
| 93 | `标题` | `標題` | 5 | server/project-summary.mjs:42 | ui-string? |
| 94 | `档` | `件` | 5 | web/src/App.tsx:3620 | ui-string? |
| 95 | `绑定议题` | `繫結議題` | 5 | shared/taskboard-automation.mjs:109 | prose? |
| 96 | `赖` | `賴` | 5 | shared/taskboard-automation.mjs:100 | prose? |
| 97 | `过` | `過` | 5 | server/jira-config.mjs:53 | ui-string? |
| 98 | `项目总结` | `專案總結` | 5 | server/project-summary.mjs:41 | ui-string? |
| 99 | `临时` | `臨時` | 4 | web/src/App.tsx:1171 | code/logic |
| 100 | `从` | `從` | 4 | server/app.mjs:2958 | code/logic |
| 101 | `对话历` | `對話歷` | 4 | web/src/components/AiChat.tsx:2796 | ui-string? |
| 102 | `并结` | `並結` | 4 | shared/taskboard-automation.mjs:113 | prose? |
| 103 | `归档议题` | `歸檔議題` | 4 | web/src/App.tsx:4111 | ui-string? |
| 104 | `抢占` | `搶佔` | 4 | shared/taskboard-automation.mjs:112 | prose? |
| 105 | `数据` | `資料` | 4 | server/app.mjs:2012 | ui-string? |
| 106 | `暂时` | `暫時` | 4 | shared/taskboard-automation.mjs:113 | prose? |
| 107 | `极` | `極` | 4 | web/src/components/AiChat.tsx:270 | ui-string? |
| 108 | `查看` | `檢視` | 4 | web/src/components/AiChat.tsx:886 | code/logic |
| 109 | `消` | `訊` | 4 | web/src/App.tsx:1890 | ui-string? |
| 110 | `符` | `元` | 4 | server/jira-config.mjs:53 | ui-string? |
| 111 | `索议题` | `尋議題` | 4 | web/src/App.tsx:3625 | ui-string? |
| 112 | `继续` | `繼續` | 4 | shared/taskboard-automation.mjs:111 | prose? |
| 113 | `编辑` | `編輯` | 4 | web/src/components/AiChat.tsx:255 | ui-string? |
| 114 | `议题标题` | `議題標題` | 4 | web/src/components/TaskContextMenu.tsx:404 | ui-string? |
| 115 | `询参数` | `詢引數` | 4 | server/app.mjs:2001 | code/logic |
| 116 | `远程` | `遠端` | 4 | shared/taskboard-automation.mjs:115 | prose? |
| 117 | `选` | `選` | 4 | shared/taskboard-automation.mjs:102 | prose? |
| 118 | `风险` | `風險` | 4 | server/project-summary.mjs:42 | ui-string? |
| 119 | `代码` | `程式碼` | 3 | shared/taskboard-automation.mjs:111 | prose? |
| 120 | `会` | `會` | 3 | web/src/api.ts:127 | ui-string? |
| 121 | `余风险` | `餘風險` | 3 | shared/taskboard-automation.mjs:113 | prose? |
| 122 | `关系` | `關係` | 3 | web/src/App.tsx:2527 | code/logic |
| 123 | `关议题` | `關議題` | 3 | web/src/components/IssueRelations.tsx:433 | ui-string? |
| 124 | `冲` | `衝` | 3 | shared/taskboard-automation.mjs:109 | prose? |
| 125 | `则` | `則` | 3 | shared/taskboard-automation.mjs:123 | prose? |
| 126 | `务状态` | `務狀態` | 3 | web/src/App.tsx:3769 | ui-string? |
| 127 | `启` | `啟` | 3 | web/src/components/ProjectAutomationMenu.tsx:191 | ui-string? |
| 128 | `响应` | `響應` | 3 | shared/taskboard-automation.mjs:111 | prose? |
| 129 | `导` | `匯` | 3 | shared/taskboard-automation.mjs:101 | prose? |
| 130 | `局` | `域` | 3 | server/database.mjs:818 | ui-string? |
| 131 | `录` | `錄` | 3 | server/app.mjs:2356 | ui-string? |
| 132 | `扫` | `掃` | 3 | shared/taskboard-automation.mjs:115 | prose? |
| 133 | `旧` | `舊` | 3 | shared/taskboard-automation.mjs:113 | prose? |
| 134 | `旧会话` | `舊會話` | 3 | shared/taskboard-automation.mjs:111 | prose? |
| 135 | `时传` | `時傳` | 3 | shared/taskboard-automation.mjs:111 | prose? |
| 136 | `暂时无` | `暫時無` | 3 | web/src/api.ts:127 | ui-string? |
| 137 | `检` | `檢` | 3 | shared/taskboard-automation.mjs:109 | prose? |
| 138 | `点` | `點` | 3 | server/project-summary.mjs:42 | ui-string? |
| 139 | `现` | `現` | 3 | shared/taskboard-automation.mjs:113 | prose? |
| 140 | `盖` | `蓋` | 3 | shared/taskboard-automation.mjs:113 | prose? |
| 141 | `础` | `礎` | 3 | shared/taskboard-automation.mjs:107 | prose? |
| 142 | `离` | `離` | 3 | web/src/components/TaskDetail.tsx:222 | code/logic |
| 143 | `稳` | `穩` | 3 | server/jira-config.mjs:114 | code/logic |
| 144 | `筛选议题` | `篩選議題` | 3 | web/src/components/TaskFilterMenu.tsx:563 | ui-string? |
| 145 | `编辑评论` | `編輯評論` | 3 | web/src/components/TaskDetail.tsx:1438 | ui-string? |
| 146 | `议题属` | `議題屬` | 3 | web/src/components/IssueListView.tsx:98 | ui-string? |
| 147 | `许` | `許` | 3 | shared/taskboard-automation.mjs:116 | prose? |
| 148 | `许开` | `許開` | 3 | shared/taskboard-automation.mjs:102 | prose? |
| 149 | `说` | `說` | 3 | server/project-summary.mjs:42 | ui-string? |
| 150 | `账号` | `賬號` | 3 | server/jira-config.mjs:19 | ui-string? |
| 151 | `还没` | `還沒` | 3 | web/src/App.tsx:1057 | ui-string? |
| 152 | `远程会话` | `遠端會話` | 3 | shared/taskboard-automation.mjs:113 | prose? |
| 153 | `选项` | `選項` | 3 | server/jira-integration.mjs:379 | ui-string? |
| 154 | `错误` | `錯誤` | 3 | shared/taskboard-automation.mjs:112 | prose? |
| 155 | `项` | `專案` | 3 | shared/taskboard-automation.mjs:128 | prose? |
| 156 | `须显` | `須顯` | 3 | shared/taskboard-automation.mjs:111 | prose? |
| 157 | `严` | `嚴` | 2 | shared/taskboard-automation.mjs:100 | prose? |
| 158 | `个对话` | `個對話` | 2 | web/src/components/TaskConversationMenu.tsx:112 | ui-string? |
| 159 | `于` | `立於` | 2 | web/src/components/IssueListView.tsx:163 | ui-string? |
| 160 | `关` | `關` | 2 | web/src/components/DashboardView.tsx:821 | ui-string? |
| 161 | `关闭结` | `關閉結` | 2 | shared/taskboard-automation.mjs:113 | prose? |
| 162 | `刚读` | `剛讀` | 2 | shared/taskboard-automation.mjs:111 | prose? |
| 163 | `务会话` | `務會話` | 2 | shared/taskboard-automation.mjs:100 | prose? |
| 164 | `务对话` | `務對話` | 2 | web/src/components/TaskConversationMenu.tsx:22 | code/logic |
| 165 | `务进` | `務進` | 2 | web/src/components/AiChat.tsx:801 | ui-string? |
| 166 | `协` | `協` | 2 | server/app.mjs:2012 | ui-string? |
| 167 | `历` | `歷` | 2 | shared/taskboard-automation.mjs:101 | prose? |
| 168 | `后` | `整理後` | 2 | web/src/components/ProjectReadmeView.tsx:129 | ui-string? |
| 169 | `复制议题` | `複製議題` | 2 | web/src/components/TaskContextMenu.tsx:394 | ui-string? |
| 170 | `实` | `實` | 2 | shared/taskboard-automation.mjs:111 | prose? |
| 171 | `对话打开` | `對話開啟` | 2 | web/src/components/TaskContextMenu.tsx:418 | ui-string? |
| 172 | `尽` | `盡` | 2 | web/src/components/ProjectAutomationMenu.tsx:212 | ui-string? |
| 173 | `属` | `屬` | 2 | web/src/components/TaskDetail.tsx:1722 | ui-string? |
| 174 | `属于当` | `屬於當` | 2 | server/jira-integration.mjs:450 | ui-string? |
| 175 | `并报` | `並報` | 2 | shared/taskboard-automation.mjs:112 | prose? |
| 176 | `并显` | `並顯` | 2 | shared/taskboard-automation.mjs:121 | prose? |
| 177 | `开标题区` | `開標題區` | 2 | web/src/components/GanttView.tsx:509 | ui-string? |
| 178 | `循环` | `迴圈` | 2 | shared/taskboard-automation.mjs:112 | prose? |
| 179 | `打开该` | `開啟該` | 2 | web/src/App.tsx:2963 | ui-string? |
| 180 | `持` | `援` | 2 | server/app.mjs:2012 | ui-string? |
| 181 | `换` | `換` | 2 | shared/taskboard-automation.mjs:109 | prose? |
| 182 | `换项目` | `換專案` | 2 | web/src/App.tsx:3416 | ui-string? |
| 183 | `据` | `據` | 2 | server/project-summary.mjs:41 | ui-string? |
| 184 | `时间` | `立時間` | 2 | web/src/components/BoardCardDisplayMenu.tsx:208 | ui-string? |
| 185 | `暂无` | `暫無` | 2 | web/src/components/DashboardView.tsx:762 | ui-string? |
| 186 | `暂无议题` | `暫無議題` | 2 | web/src/App.tsx:3892 | ui-string? |
| 187 | `机侧会暂` | `機側會暫` | 2 | shared/taskboard-automation.mjs:130 | prose? |
| 188 | `查看对话` | `檢視對話` | 2 | web/src/components/TaskDetail.tsx:368 | ui-string? |
| 189 | `查看文件` | `檢視檔案` | 2 | web/src/components/AiChat.tsx:880 | code/logic |
| 190 | `查看详` | `檢視詳` | 2 | web/src/components/AiChat.tsx:908 | code/logic |
| 191 | `标状态` | `標狀態` | 2 | server/jira-integration.mjs:343 | ui-string? |
| 192 | `标签` | `立標籤` | 2 | web/src/components/LabelPicker.tsx:120 | sql/db |
| 193 | `标记为` | `標記為` | 2 | shared/taskboard-automation.mjs:117 | prose? |
| 194 | `标题区` | `標題區` | 2 | web/src/components/GanttView.tsx:510 | ui-string? |
| 195 | `测` | `測` | 2 | shared/taskboard-automation.mjs:113 | prose? |
| 196 | `添加标签` | `新增標籤` | 2 | web/src/components/LabelPicker.tsx:152 | ui-string? |
| 197 | `添加筛选` | `新增篩選` | 2 | web/src/components/TaskFilterMenu.tsx:481 | ui-string? |
| 198 | `添加评论` | `新增評論` | 2 | web/src/components/TaskDetail.tsx:1492 | ui-string? |
| 199 | `添加说` | `新增說` | 2 | web/src/components/ProjectReadmeView.tsx:215 | ui-string? |
| 200 | `源码` | `原始碼` | 2 | web/src/components/MarkdownDocument.tsx:386 | ui-string? |
| 201 | `状态写` | `狀態寫` | 2 | shared/taskboard-automation.mjs:109 | prose? |
| 202 | `目录` | `錄` | 2 | shared/taskboard-automation.mjs:128 | prose? |
| 203 | `目录对应` | `錄對應` | 2 | web/src/App.tsx:3769 | ui-string? |
| 204 | `确远程项目` | `確遠端專案對` | 2 | shared/taskboard-automation.mjs:107 | prose? |
| 205 | `索` | `尋` | 2 | web/src/App.tsx:3640 | ui-string? |
| 206 | `索资` | `尋資` | 2 | web/src/components/AiChat.tsx:810 | ui-string? |
| 207 | `级` | `級` | 2 | server/jira-integration.mjs:399 | ui-string? |
| 208 | `级为` | `級為` | 2 | shared/taskboard-automation.mjs:123 | prose? |
| 209 | `终态` | `終態` | 2 | shared/taskboard-automation.mjs:113 | prose? |
| 210 | `给` | `給` | 2 | server/app.mjs:2505 | ui-string? |
| 211 | `编辑议题` | `編輯議題` | 2 | web/src/components/TaskContextMenu.tsx:369 | ui-string? |
| 212 | `计进` | `計進` | 2 | web/src/components/DashboardView.tsx:341 | ui-string? |
| 213 | `议题内` | `議題內` | 2 | shared/taskboard-automation.mjs:102 | prose? |
| 214 | `访问` | `訪問` | 2 | web/src/components/AiChat.tsx:3347 | ui-string? |
| 215 | `评论对话` | `評論對話` | 2 | web/src/components/TaskConversationMenu.tsx:21 | ui-string? |
| 216 | `请刷` | `請重` | 2 | web/src/components/ProjectReadmeView.tsx:129 | ui-string? |
| 217 | `请检` | `請檢` | 2 | server/jira-integration.mjs:184 | ui-string? |
| 218 | `赖条` | `賴條` | 2 | shared/taskboard-automation.mjs:102 | prose? |
| 219 | `跃` | `躍` | 2 | shared/taskboard-automation.mjs:113 | prose? |
| 220 | `载` | `載` | 2 | shared/taskboard-automation.mjs:111 | prose? |
| 221 | `输` | `輸` | 2 | server/jira-integration.mjs:413 | ui-string? |
| 222 | `达` | `達` | 2 | shared/taskboard-automation.mjs:113 | prose? |
| 223 | `过该议题` | `過該議題` | 2 | shared/taskboard-automation.mjs:112 | prose? |
| 224 | `选择对话` | `選擇對話` | 2 | web/src/components/AiChat.tsx:2790 | ui-string? |
| 225 | `销` | `銷` | 2 | web/src/App.tsx:4150 | ui-string? |
| 226 | `间` | `間` | 2 | web/src/components/ProjectAutomationMenu.tsx:232 | ui-string? |
| 227 | `陈旧发` | `陳舊發` | 2 | shared/taskboard-automation.mjs:112 | prose? |
| 228 | `随后结` | `隨後結` | 2 | shared/taskboard-automation.mjs:110 | prose? |
| 229 | `隐` | `隱` | 2 | web/src/App.tsx:3655 | ui-string? |
| 230 | `项目` | `立專案` | 2 | web/src/App.tsx:3530 | sql/db |
| 231 | `验证结` | `驗證結` | 2 | shared/taskboard-automation.mjs:117 | prose? |
| 232 | `默认` | `預設` | 2 | web/src/components/TaskFilterMenu.tsx:208 | ui-string? |
| 233 | `与保` | `與儲` | 1 | shared/taskboard-automation.mjs:113 | prose? |
| 234 | `个历` | `個歷` | 1 | web/src/components/AiChat.tsx:2919 | ui-string? |
| 235 | `个实` | `個` | 1 | server/jira-integration.mjs:267 | ui-string? |
| 236 | `个文件` | `個檔案` | 1 | web/src/components/AiChat.tsx:1057 | ui-string? |
| 237 | `个条` | `個條` | 1 | web/src/components/TaskFilterMenu.tsx:563 | ui-string? |
| 238 | `个筛选条` | `個篩選條` | 1 | web/src/components/TaskFilterMenu.tsx:568 | ui-string? |
| 239 | `个简` | `個簡` | 1 | web/src/components/TaskEditor.tsx:358 | ui-string? |
| 240 | `个顶层议题` | `個頂層議題` | 1 | web/src/components/DashboardView.tsx:761 | prose? |
| 241 | `为项目负责` | `為專案負責` | 1 | server/project-summary.mjs:41 | ui-string? |
| 242 | `为默认` | `為預設` | 1 | web/src/components/BoardCardDisplayMenu.tsx:337 | ui-string? |
| 243 | `义` | `義` | 1 | web/src/components/TaskEditor.tsx:719 | ui-string? |
| 244 | `了` | `瞭` | 1 | web/src/components/AiChat.tsx:3177 | ui-string? |
| 245 | `云` | `雲` | 1 | server/app.mjs:2012 | ui-string? |
| 246 | `互联网时` | `網際網路時` | 1 | web/src/components/AiChat.tsx:255 | ui-string? |
| 247 | `仅处` | `僅處` | 1 | shared/taskboard-automation.mjs:102 | prose? |
| 248 | `仅对检测` | `僅對檢測` | 1 | web/src/components/AiChat.tsx:256 | ui-string? |
| 249 | `从当` | `從當` | 1 | web/src/components/AiChat.tsx:2790 | ui-string? |
| 250 | `仪` | `儀` | 1 | web/src/App.tsx:3587 | ui-string? |
| 251 | `们` | `們` | 1 | shared/taskboard-automation.mjs:101 | prose? |
| 252 | `会话处` | `會話處` | 1 | shared/taskboard-automation.mjs:123 | prose? |
| 253 | `会话绑定` | `會話繫結` | 1 | shared/taskboard-automation.mjs:121 | prose? |
| 254 | `会话认领` | `會話認領` | 1 | shared/taskboard-automation.mjs:123 | prose? |
| 255 | `传旧` | `傳舊` | 1 | shared/taskboard-automation.mjs:123 | prose? |
| 256 | `传输账号` | `傳輸賬號` | 1 | web/src/components/JiraConnectionDialog.tsx:87 | ui-string? |
| 257 | `体` | `體` | 1 | web/src/App.tsx:2528 | code/logic |
| 258 | `侧边栏` | `側邊欄` | 1 | web/src/App.tsx:3405 | ui-string? |
| 259 | `侧边栏显` | `側邊欄顯` | 1 | web/src/components/BoardCardDisplayMenu.tsx:265 | ui-string? |
| 260 | `关联` | `關聯` | 1 | web/src/components/TaskEditor.tsx:659 | code/logic |
| 261 | `关联对话` | `關聯對話` | 1 | web/src/components/TaskConversationMenu.tsx:148 | ui-string? |
| 262 | `关闭显` | `關閉顯` | 1 | web/src/components/BoardCardDisplayMenu.tsx:255 | ui-string? |
| 263 | `关闭编辑` | `關閉編輯` | 1 | web/src/components/TaskEditor.tsx:495 | ui-string? |
| 264 | `内` | `內` | 1 | web/src/App.tsx:2533 | code/logic |
| 265 | `内网` | `內網` | 1 | web/src/components/JiraConnectionDialog.tsx:87 | ui-string? |
| 266 | `内网连接` | `內網連線` | 1 | server/jira-integration.mjs:184 | ui-string? |
| 267 | `内置` | `內建` | 1 | web/src/components/TaskConversationMenu.tsx:18 | code/logic |
| 268 | `刷` | `重` | 1 | integrations/deepseek-harness/client.js:98 | ui-string? |
| 269 | `前缀` | `字首` | 1 | shared/taskboard-automation.mjs:129 | ui-string? |
| 270 | `办设置` | `辦設定` | 1 | web/src/components/ProjectAutomationMenu.tsx:165 | ui-string? |
| 271 | `加载` | `載入` | 1 | web/src/components/TaskDetail.tsx:1318 | ui-string? |
| 272 | `加载议题` | `載入議題` | 1 | web/src/App.tsx:3860 | ui-string? |
| 273 | `加载议题时` | `載入議題時` | 1 | web/src/App.tsx:882 | ui-string? |
| 274 | `加载项目` | `載入專案` | 1 | web/src/components/ProjectReadmeView.tsx:146 | ui-string? |
| 275 | `务保` | `務儲` | 1 | shared/taskboard-automation.mjs:117 | prose? |
| 276 | `务条` | `務條` | 1 | web/src/components/ProjectAutomationMenu.tsx:92 | ui-string? |
| 277 | `务绑定` | `務繫結` | 1 | shared/taskboard-automation.mjs:111 | prose? |
| 278 | `务说` | `務說` | 1 | web/src/components/ProjectAutomationMenu.tsx:309 | ui-string? |
| 279 | `动归档` | `動歸檔` | 1 | server/app.mjs:3004 | code/logic |
| 280 | `动状态` | `動狀態` | 1 | shared/taskboard-automation.mjs:103 | prose? |
| 281 | `动认领开关` | `動認領開關` | 1 | web/src/components/ProjectAutomationMenu.tsx:175 | ui-string? |
| 282 | `动读` | `動讀` | 1 | shared/taskboard-automation.mjs:111 | prose? |
| 283 | `区` | `區` | 1 | web/src/components/AiChat.tsx:3349 | ui-string? |
| 284 | `参与` | `參與` | 1 | web/src/components/TaskCard.tsx:248 | code/logic |
| 285 | `参数保` | `引數儲` | 1 | shared/taskboard-automation.mjs:116 | prose? |
| 286 | `发布` | `釋出` | 1 | web/src/components/TaskDetail.tsx:1656 | ui-string? |
| 287 | `变状态为` | `變狀態為` | 1 | web/src/components/TaskDetail.tsx:1635 | ui-string? |
| 288 | `只` | `隻` | 1 | shared/taskboard-automation.mjs:109 | prose? |
| 289 | `号` | `號` | 1 | server/jira-config.mjs:53 | ui-string? |
| 290 | `后无` | `後無` | 1 | web/src/App.tsx:4080 | ui-string? |
| 291 | `后继续执` | `後繼續執` | 1 | shared/taskboard-automation.mjs:113 | prose? |
| 292 | `后续创` | `後續` | 1 | shared/taskboard-automation.mjs:132 | prose? |
| 293 | `后让` | `後讓` | 1 | shared/taskboard-automation.mjs:111 | prose? |
| 294 | `后记录响应` | `後記錄響應` | 1 | shared/taskboard-automation.mjs:111 | prose? |
| 295 | `周` | `週` | 1 | web/src/components/TaskDetail.tsx:1887 | ui-string? |
| 296 | `周后` | `週後` | 1 | web/src/components/TaskEditor.tsx:722 | code/logic |
| 297 | `周结` | `週結` | 1 | web/src/components/TaskEditor.tsx:721 | code/logic |
| 298 | `响应丢` | `響應丟` | 1 | shared/taskboard-automation.mjs:116 | prose? |
| 299 | `复制文件` | `複製檔案` | 1 | web/src/components/DescriptionDocument.tsx:83 | code/logic |
| 300 | `复制标题` | `複製標題` | 1 | web/src/components/TaskContextMenu.tsx:401 | ui-string? |
| 301 | `复制终` | `複製終` | 1 | web/src/components/TaskDetail.tsx:390 | ui-string? |
| 302 | `复制链接` | `複製連結` | 1 | web/src/components/TaskDetail.tsx:1719 | ui-string? |
| 303 | `复启动旧会话` | `複啟動舊會話` | 1 | shared/taskboard-automation.mjs:101 | prose? |
| 304 | `复对话` | `復對話` | 1 | web/src/components/AiChat.tsx:2880 | ui-string? |
| 305 | `复议题` | `複議題` | 1 | web/src/components/TaskEditor.tsx:366 | ui-string? |
| 306 | `复频` | `複頻` | 1 | web/src/components/TaskEditor.tsx:729 | ui-string? |
| 307 | `实现` | `實現` | 1 | shared/taskboard-automation.mjs:113 | prose? |
| 308 | `实际` | `實際` | 1 | web/src/App.tsx:1392 | ui-string? |
| 309 | `实际开发` | `實際開發` | 1 | shared/taskboard-automation.mjs:107 | prose? |
| 310 | `对` | `對` | 1 | web/src/components/AiChat.tsx:3349 | ui-string? |
| 311 | `对后` | `對後` | 1 | shared/taskboard-automation.mjs:116 | prose? |
| 312 | `对话创` | `對話` | 1 | web/src/components/AiChat.tsx:2922 | ui-string? |
| 313 | `对话暂时` | `對話暫時` | 1 | web/src/components/AiChat.tsx:2934 | ui-string? |
| 314 | `对项变` | `對項變` | 1 | shared/taskboard-automation.mjs:116 | prose? |
| 315 | `射该项` | `該專案` | 1 | web/src/App.tsx:1091 | ui-string? |
| 316 | `将当` | `將當` | 1 | shared/taskboard-automation.mjs:115 | prose? |
| 317 | `布` | `佈` | 1 | web/src/components/DashboardView.tsx:989 | ui-string? |
| 318 | `带该标签时` | `帶該標籤時` | 1 | shared/taskboard-automation.mjs:101 | prose? |
| 319 | `帮` | `幫` | 1 | web/src/components/AiChat.tsx:219 | sql/db |
| 320 | `并` | `併` | 1 | shared/taskboard-automation.mjs:123 | prose? |
| 321 | `并复` | `並複` | 1 | shared/taskboard-automation.mjs:103 | prose? |
| 322 | `并导` | `並匯` | 1 | web/src/App.tsx:3782 | ui-string? |
| 323 | `并记录` | `並記錄` | 1 | shared/taskboard-automation.mjs:111 | prose? |
| 324 | `并记录响应` | `並記錄響應` | 1 | shared/taskboard-automation.mjs:113 | prose? |
| 325 | `并说` | `並說` | 1 | shared/taskboard-automation.mjs:113 | prose? |
| 326 | `并验证后` | `並驗證後` | 1 | shared/taskboard-automation.mjs:125 | prose? |
| 327 | `应` | `應` | 1 | web/src/components/AiChat.tsx:3171 | ui-string? |
| 328 | `应开` | `應開` | 1 | shared/taskboard-automation.mjs:102 | prose? |
| 329 | `开侧边栏` | `開側邊欄` | 1 | web/src/App.tsx:3406 | ui-string? |
| 330 | `开编辑` | `開編輯` | 1 | web/src/components/TaskEditor.tsx:485 | ui-string? |
| 331 | `归档状态` | `歸檔狀態` | 1 | web/src/components/TaskDetail.tsx:237 | ui-string? |
| 332 | `录` | `入` | 1 | server/jira-integration.mjs:193 | ui-string? |
| 333 | `录` | `錄對` | 1 | web/src/App.tsx:3123 | ui-string? |
| 334 | `户` | `戶` | 1 | web/src/components/AiChat.tsx:3110 | ui-string? |
| 335 | `户显` | `者顯` | 1 | server/jira-config.mjs:117 | code/logic |
| 336 | `户输` | `者輸` | 1 | shared/taskboard-automation.mjs:117 | prose? |
| 337 | `打开对话` | `開啟對話` | 1 | web/src/components/TaskConversationMenu.tsx:115 | ui-string? |
| 338 | `找` | `詢` | 1 | shared/taskboard-automation.mjs:123 | prose? |
| 339 | `持读` | `援讀` | 1 | web/src/components/ProjectAutomationMenu.tsx:220 | ui-string? |
| 340 | `据额` | `據額` | 1 | web/src/components/ProjectAutomationMenu.tsx:191 | ui-string? |
| 341 | `接口` | `介面` | 1 | server/app.mjs:2047 | code/logic |
| 342 | `数组` | `陣列` | 1 | server/jira-config.mjs:68 | code/logic |
| 343 | `文件无` | `檔案無` | 1 | server/jira-config.mjs:94 | code/logic |
| 344 | `无优` | `無優` | 1 | web/src/i18n.tsx:48 | ui-string? |
| 345 | `无标签` | `無標籤` | 1 | web/src/components/TaskDetail.tsx:270 | code/logic |
| 346 | `旧会话规则处` | `舊會話規則處` | 1 | shared/taskboard-automation.mjs:121 | prose? |
| 347 | `时` | `稱時` | 1 | server/jira-integration.mjs:413 | ui-string? |
| 348 | `时记` | `立時記` | 1 | web/src/components/AiChat.tsx:2922 | ui-string? |
| 349 | `时间线` | `時間線` | 1 | web/src/components/GanttView.tsx:524 | sql/db |
| 350 | `时间轴视图选项` | `時間軸檢視選項` | 1 | web/src/App.tsx:3659 | ui-string? |
| 351 | `权限` | `許可權` | 1 | web/src/components/AiChat.tsx:3168 | ui-string? |
| 352 | `条` | `條` | 1 | web/src/components/GanttView.tsx:523 | ui-string? |
| 353 | `条历` | `條歷` | 1 | shared/taskboard-automation.mjs:114 | prose? |
| 354 | `条消` | `條訊` | 1 | web/src/components/AiChat.tsx:2910 | ui-string? |
| 355 | `松开添加文件` | `鬆開新增檔案` | 1 | web/src/components/AiChat.tsx:2948 | ui-string? |
| 356 | `查看输` | `檢視輸` | 1 | web/src/components/AiChat.tsx:906 | code/logic |
| 357 | `标创` | `標` | 1 | shared/taskboard-automation.mjs:113 | prose? |
| 358 | `标签数据` | `標籤資料` | 1 | web/src/components/DashboardView.tsx:1007 | ui-string? |
| 359 | `桥` | `橋` | 1 | web/src/App.tsx:1890 | ui-string? |
| 360 | `添加关联议题` | `新增關聯議題` | 1 | web/src/components/TaskEditor.tsx:703 | code/logic |
| 361 | `添加并` | `新增並對` | 1 | web/src/App.tsx:1091 | ui-string? |
| 362 | `添加议题` | `新增議題` | 1 | web/src/App.tsx:3796 | ui-string? |
| 363 | `满` | `滿` | 1 | shared/taskboard-automation.mjs:103 | prose? |
| 364 | `现问题` | `現問題` | 1 | web/src/App.tsx:882 | ui-string? |
| 365 | `电脑` | `電腦` | 1 | web/src/components/AiChat.tsx:257 | ui-string? |
| 366 | `盖该绑定` | `蓋該繫結` | 1 | shared/taskboard-automation.mjs:109 | prose? |
| 367 | `盘` | `盤` | 1 | web/src/App.tsx:3587 | ui-string? |
| 368 | `础项目` | `礎專案` | 1 | shared/taskboard-automation.mjs:110 | prose? |
| 369 | `确` | `確對` | 1 | shared/taskboard-automation.mjs:110 | prose? |
| 370 | `确认后` | `確認後` | 1 | shared/taskboard-automation.mjs:117 | prose? |
| 371 | `确认旧会话` | `確認舊會話` | 1 | shared/taskboard-automation.mjs:114 | prose? |
| 372 | `确认项目` | `確認專案` | 1 | shared/taskboard-automation.mjs:109 | prose? |
| 373 | `确记录` | `確記錄` | 1 | shared/taskboard-automation.mjs:110 | prose? |
| 374 | `积压` | `積壓` | 1 | server/project-summary.mjs:8 | ui-string? |
| 375 | `称筛选项目` | `稱篩選專案` | 1 | web/src/App.tsx:3433 | ui-string? |
| 376 | `筛选会` | `篩選會` | 1 | web/src/components/OtherTasksPanel.tsx:342 | ui-string? |
| 377 | `筛选项` | `篩選項` | 1 | web/src/components/TaskFilterMenu.tsx:535 | ui-string? |
| 378 | `筛选项目` | `篩選專案` | 1 | web/src/App.tsx:3442 | ui-string? |
| 379 | `简体` | `簡體` | 1 | server/project-summary.mjs:42 | ui-string? |
| 380 | `索标签` | `尋標籤` | 1 | web/src/components/LabelPicker.tsx:153 | ui-string? |
| 381 | `索结` | `尋結` | 1 | server/jira-integration.mjs:233 | code/logic |
| 382 | `紧` | `緊` | 1 | web/src/i18n.tsx:49 | ui-string? |
| 383 | `级发` | `級發` | 1 | shared/taskboard-automation.mjs:123 | prose? |
| 384 | `终访问` | `終訪問` | 1 | server/jira-integration.mjs:197 | code/logic |
| 385 | `终询问` | `終詢問` | 1 | web/src/components/AiChat.tsx:255 | ui-string? |
| 386 | `经办` | `經辦` | 1 | server/app.mjs:2921 | code/logic |
| 387 | `绑定写` | `繫結寫` | 1 | shared/taskboard-automation.mjs:116 | prose? |
| 388 | `绑定时` | `繫結時` | 1 | shared/taskboard-automation.mjs:111 | prose? |
| 389 | `绑定议题处` | `繫結議題處` | 1 | shared/taskboard-automation.mjs:123 | prose? |
| 390 | `给远程会话` | `給遠端會話` | 1 | shared/taskboard-automation.mjs:113 | prose? |
| 391 | `继续时` | `繼續時` | 1 | shared/taskboard-automation.mjs:117 | prose? |
| 392 | `编辑于` | `編輯於` | 1 | web/src/components/TaskDetail.tsx:1410 | sql/db |
| 393 | `编辑项目` | `編輯專案` | 1 | web/src/components/ProjectReadmeView.tsx:234 | ui-string? |
| 394 | `补偿` | `補償` | 1 | shared/taskboard-automation.mjs:115 | prose? |
| 395 | `视为` | `視為` | 1 | shared/taskboard-automation.mjs:116 | prose? |
| 396 | `视为远程` | `視為遠端` | 1 | shared/taskboard-automation.mjs:115 | prose? |
| 397 | `计` | `計` | 1 | web/src/components/DashboardView.tsx:762 | ui-string? |
| 398 | `计划` | `計劃` | 1 | web/src/components/AiChat.tsx:800 | ui-string? |
| 399 | `认领会` | `認領會` | 1 | shared/taskboard-automation.mjs:101 | prose? |
| 400 | `认领发` | `認領發` | 1 | shared/taskboard-automation.mjs:113 | prose? |
| 401 | `认领后` | `認領後` | 1 | shared/taskboard-automation.mjs:121 | prose? |
| 402 | `认领时保` | `認領時儲` | 1 | shared/taskboard-automation.mjs:125 | prose? |
| 403 | `认领议题` | `認領議題` | 1 | shared/taskboard-automation.mjs:115 | prose? |
| 404 | `让` | `讓` | 1 | web/src/App.tsx:3769 | ui-string? |
| 405 | `议题` | `立議題` | 1 | web/src/components/TaskEditor.tsx:779 | sql/db |
| 406 | `议题后` | `立議題後` | 1 | web/src/components/GanttView.tsx:524 | sql/db |
| 407 | `议题属于` | `議題屬於` | 1 | web/src/components/IssueRelations.tsx:302 | ui-string? |
| 408 | `议题编号` | `議題編號` | 1 | shared/taskboard-automation.mjs:113 | prose? |
| 409 | `议题详` | `議題詳` | 1 | web/src/components/TaskDetail.tsx:1068 | ui-string? |
| 410 | `议题贡献图` | `議題貢獻圖` | 1 | web/src/components/DashboardView.tsx:935 | ui-string? |
| 411 | `议题链接` | `議題連結` | 1 | web/src/components/TaskDetail.tsx:1715 | ui-string? |
| 412 | `记录关键` | `記錄關鍵` | 1 | shared/taskboard-automation.mjs:125 | prose? |
| 413 | `记录响应` | `記錄響應` | 1 | shared/taskboard-automation.mjs:121 | prose? |
| 414 | `记录实际` | `記錄實際` | 1 | shared/taskboard-automation.mjs:123 | prose? |
| 415 | `许并发` | `許併傳` | 1 | web/src/components/AiChat.tsx:3372 | ui-string? |
| 416 | `访问互联网` | `訪問網際網路` | 1 | web/src/components/AiChat.tsx:257 | ui-string? |
| 417 | `访问权限` | `訪問許可權` | 1 | web/src/components/AiChat.tsx:220 | ui-string? |
| 418 | `评论写` | `評論寫` | 1 | shared/taskboard-automation.mjs:114 | prose? |
| 419 | `评论后` | `評論後` | 1 | web/src/components/ProjectAutomationMenu.tsx:309 | ui-string? |
| 420 | `询问` | `詢問` | 1 | web/src/components/AiChat.tsx:2988 | ui-string? |
| 421 | `该优` | `該優` | 1 | server/jira-integration.mjs:379 | ui-string? |
| 422 | `该对话绑定` | `該對話繫結` | 1 | web/src/App.tsx:2948 | ui-string? |
| 423 | `该旧` | `該舊` | 1 | shared/taskboard-automation.mjs:123 | prose? |
| 424 | `该议题后续` | `該議題後續` | 1 | shared/taskboard-automation.mjs:109 | prose? |
| 425 | `该议题绑定` | `該議題繫結` | 1 | shared/taskboard-automation.mjs:124 | ui-string? |
| 426 | `该项` | `該項` | 1 | shared/taskboard-automation.mjs:110 | prose? |
| 427 | `该项目还` | `該專案還` | 1 | web/src/App.tsx:4111 | ui-string? |
| 428 | `该项视为` | `該項視為` | 1 | shared/taskboard-automation.mjs:123 | prose? |
| 429 | `请为议题` | `請為議題` | 1 | web/src/components/TaskEditor.tsx:358 | ui-string? |
| 430 | `请将` | `請將` | 1 | web/src/App.tsx:3782 | ui-string? |
| 431 | `请选择项目` | `請選擇專案` | 1 | web/src/components/TaskEditor.tsx:352 | code/logic |
| 432 | `贡献` | `貢獻` | 1 | web/src/components/DashboardView.tsx:880 | ui-string? |
| 433 | `贡献图` | `貢獻圖` | 1 | web/src/components/DashboardView.tsx:916 | ui-string? |
| 434 | `贡献强` | `貢獻強` | 1 | web/src/components/DashboardView.tsx:953 | ui-string? |
| 435 | `败时` | `敗時` | 1 | shared/taskboard-automation.mjs:115 | prose? |
| 436 | `账户无` | `賬戶無` | 1 | web/src/components/ProjectAutomationMenu.tsx:223 | ui-string? |
| 437 | `贴板` | `貼簿` | 1 | web/src/App.tsx:2901 | code/logic |
| 438 | `轮当` | `輪當` | 1 | shared/taskboard-automation.mjs:115 | prose? |
| 439 | `轻` | `輕` | 1 | web/src/components/ProjectAutomationMenu.tsx:45 | ui-string? |
| 440 | `迁` | `遷` | 1 | shared/taskboard-automation.mjs:123 | prose? |
| 441 | `过带` | `過帶` | 1 | shared/taskboard-automation.mjs:101 | prose? |
| 442 | `过并报` | `過並報` | 1 | shared/taskboard-automation.mjs:102 | prose? |
| 443 | `过并结` | `過並結` | 1 | shared/taskboard-automation.mjs:103 | prose? |
| 444 | `这个` | `這個` | 1 | shared/taskboard-automation.mjs:111 | prose? |
| 445 | `这个议题` | `這個議題` | 1 | web/src/components/TaskEditor.tsx:404 | code/logic |
| 446 | `这条评论` | `這條評論` | 1 | web/src/components/TaskDetail.tsx:1942 | sql/db |
| 447 | `这里` | `這裡` | 1 | web/src/components/GanttView.tsx:524 | sql/db |
| 448 | `远程` | `立遠端` | 1 | shared/taskboard-automation.mjs:113 | prose? |
| 449 | `远程会话时` | `遠端會話時` | 1 | shared/taskboard-automation.mjs:117 | prose? |
| 450 | `远程会话运` | `遠端會話執` | 1 | shared/taskboard-automation.mjs:111 | prose? |
| 451 | `远程对话` | `遠端對話` | 1 | web/src/App.tsx:2963 | ui-string? |
| 452 | `连接后` | `連線後` | 1 | server/jira-integration.mjs:267 | ui-string? |
| 453 | `连接并` | `連線並` | 1 | web/src/components/JiraConnectionDialog.tsx:147 | ui-string? |
| 454 | `连接当` | `連線當` | 1 | server/app.mjs:2012 | ui-string? |
| 455 | `连接接口` | `連線介面` | 1 | server/app.mjs:2001 | code/logic |
| 456 | `选择关系议题` | `選擇關係議題` | 1 | web/src/components/TaskEditor.tsx:705 | ui-string? |
| 457 | `选择项目` | `選擇專案` | 1 | web/src/App.tsx:1037 | code/logic |
| 458 | `钟` | `鐘` | 1 | web/src/components/ProjectAutomationMenu.tsx:237 | ui-string? |
| 459 | `钟检` | `鐘檢` | 1 | shared/taskboard-automation.mjs:128 | prose? |
| 460 | `随后` | `隨後` | 1 | shared/taskboard-automation.mjs:115 | prose? |
| 461 | `页标记` | `頁標記` | 1 | server/jira-integration.mjs:233 | code/logic |
| 462 | `项时` | `項時` | 1 | shared/taskboard-automation.mjs:110 | prose? |
| 463 | `项目后` | `專案後` | 1 | web/src/components/AiChat.tsx:2925 | ui-string? |
| 464 | `项目文件` | `專案檔案` | 1 | shared/taskboard-automation.mjs:107 | prose? |
| 465 | `项目筛选` | `專案篩選` | 1 | web/src/App.tsx:3448 | ui-string? |
| 466 | `项目还没` | `專案還沒` | 1 | web/src/App.tsx:3767 | ui-string? |
| 467 | `须传` | `須傳` | 1 | shared/taskboard-automation.mjs:111 | prose? |
| 468 | `预计` | `預計` | 1 | web/src/components/ProjectAutomationMenu.tsx:212 | ui-string? |
| 469 | `领` | `領` | 1 | shared/taskboard-automation.mjs:121 | prose? |
| 470 | `验旧会话` | `驗舊會話` | 1 | shared/taskboard-automation.mjs:123 | prose? |
| 471 | `验证并` | `驗證並` | 1 | shared/taskboard-automation.mjs:113 | prose? |
| 472 | `骤` | `驟` | 1 | shared/taskboard-automation.mjs:111 | prose? |
| 473 | `默认隐` | `預設隱` | 1 | web/src/components/BoardCardDisplayMenu.tsx:325 | ui-string? |

## 逐條上下文（節錄）

### 1. `议题` → `議題`（49 次）

- server/app.mjs:2505
  - 舊：`"请在 Jira 中新建议题，Taskboard 当前只同步已分配给你的任务",`
  - 新：`"請在 Jira 中新建議題，Taskboard 當前只同步已分配給你的任務",`
- shared/taskboard-automation.mjs:100
  - 舊：`"从返回的 todo 中只选择依赖已完成的议题：relations.blockedBy 为空，或其中每个依赖的 status 都严格等于 done。无依赖的 todo 仍可并行处理`
  - 新：`"從返回的 todo 中只選擇依賴已完成的議題：relations.blockedBy 為空，或其中每個依賴的 status 都嚴格等於 done。無依賴的 todo 仍可並行處理`
- shared/taskboard-automation.mjs:101
  - 舊：`"跳过带 ssh-import 标签的议题：它们是历史 SSH 会话的导入记录，不是新工作，认领会重复启动旧会话。所有 todo 都带该标签时本轮直接结束，不改状态、不暂停自动化。`
  - 新：`"跳過帶 ssh-import 標籤的議題：它們是歷史 SSH 會話的匯入記錄，不是新工作，認領會重複啟動舊會話。所有 todo 都帶該標籤時本輪直接結束，不改狀態、不暫停自動化。`
- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`
- shared/taskboard-automation.mjs:115
  - 舊：`"仅当 send_message_to_thread 成功，或 create_thread 成功返回远程 threadId，才视为远程 worker 已确认。未绑定议题在 crea`
  - 新：`"僅當 send_message_to_thread 成功，或 create_thread 成功返回遠端 threadId，才視為遠端 worker 已確認。未繫結議題在 crea`
- shared/taskboard-automation.mjs:121
  - 舊：``确认允许开始后，只有 threadId 和 threadBinding 都为空且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前认领。认领必须使用刚读取的 ve`
  - 新：``確認允許開始後，只有 threadId 和 threadBinding 都為空且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前認領。認領必須使用剛讀取的 v`
- …另 43 處同條目

### 2. `务` → `務`（47 次）

- integrations/deepseek-harness/client.js:82
  - 舊：`"aria-label": "任务面板",`
  - 新：`"aria-label": "任務面板",`
- integrations/deepseek-harness/client.js:87
  - 舊：`React.createElement("strong", null, "任务面板"),`
  - 新：`React.createElement("strong", null, "任務面板"),`
- integrations/deepseek-harness/client.js:126
  - 舊：`title: "任务面板",`
  - 新：`title: "任務面板",`
- integrations/deepseek-harness/client.js:127
  - 舊：`"aria-label": "任务面板",`
  - 新：`"aria-label": "任務面板",`
- integrations/deepseek-harness/client.js:133
  - 舊：`wide && React.createElement("span", { className: "dsh-codex-taskboard-label" }, "任务面板"),`
  - 新：`wide && React.createElement("span", { className: "dsh-codex-taskboard-label" }, "任務面板"),`
- server/app.mjs:2505
  - 舊：`"请在 Jira 中新建议题，Taskboard 当前只同步已分配给你的任务",`
  - 新：`"請在 Jira 中新建議題，Taskboard 當前只同步已分配給你的任務",`
- …另 41 處同條目

### 3. `当` → `當`（42 次）

- server/app.mjs:2505
  - 舊：`"请在 Jira 中新建议题，Taskboard 当前只同步已分配给你的任务",`
  - 新：`"請在 Jira 中新建議題，Taskboard 當前只同步已分配給你的任務",`
- server/jira-integration.mjs:267
  - 舊：`"当前 Jira 地址指向了另一个实例，请重新连接后再操作",`
  - 新：`"當前 Jira 地址指向了另一個例項，請重新連線後再操作",`
- server/jira-integration.mjs:343
  - 舊：``Jira 当前工作流不能将 ${issueKey} 移到目标状态`,`
  - 新：``Jira 當前工作流不能將 ${issueKey} 移到目標狀態`,`
- server/project-summary.mjs:42
  - 舊：`"要求：只输出一段 60 至 120 字的简体中文；直接说明当前进展、主要风险或阻碍、下一步重点；不要使用标题、列表或 Markdown；不要调用工具。",`
  - 新：`"要求：只輸出一段 60 至 120 字的簡體中文；直接說明當前進展、主要風險或阻礙、下一步重點；不要使用標題、列表或 Markdown；不要呼叫工具。",`
- shared/taskboard-automation.mjs:102
  - 舊：`"每次仅处理一个符合依赖条件的 todo：选定后先用 issue get 读取最新议题内容，并用 comment list 读取全部评论。根据描述和最新评论判断是否允许开始；若其中`
  - 新：`"每次僅處理一個符合依賴條件的 todo：選定後先用 issue get 讀取最新議題內容，並用 comment list 讀取全部評論。根據描述和最新評論判斷是否允許開始；若其中`
- shared/taskboard-automation.mjs:107
  - 舊：``本自动化仅在本机作为任务面板控制器运行；实际开发必须派发到 Codex SSH 远程项目。导入项目的基础 identity 是 projectId=${JSON.stringif`
  - 新：``本自動化僅在本機作為任務面板控制器執行；實際開發必須派發到 Codex SSH 遠端專案。匯入專案的基礎 identity 是 projectId=${JSON.stringif`
- …另 36 處同條目

### 4. `项目` → `專案`（42 次）

- server/app.mjs:2903
  - 舊：`"本地任务不能移入 Jira 同步项目",`
  - 新：`"本地任務不能移入 Jira 同步專案",`
- server/app.mjs:2918
  - 舊：`throw new ApiError(409, "JIRA_PROJECT_MOVE_UNAVAILABLE", "Jira 任务不能移到本地项目");`
  - 新：`throw new ApiError(409, "JIRA_PROJECT_MOVE_UNAVAILABLE", "Jira 任務不能移到本地專案");`
- server/jira-config.mjs:68
  - 舊：`throw new JiraConfigError("INVALID_JIRA_PROJECTS", "Jira 项目必须是最多 20 项的数组");`
  - 新：`throw new JiraConfigError("INVALID_JIRA_PROJECTS", "Jira 專案必須是最多 20 項的陣列");`
- server/jira-config.mjs:79
  - 舊：`"Jira 项目名称或 Key 不能为空、不能包含控制字符，且不能超过 128 个字符",`
  - 新：`"Jira 專案名稱或 Key 不能為空、不能包含控制字元，且不能超過 128 個字元",`
- shared/taskboard-automation.mjs:107
  - 舊：``本自动化仅在本机作为任务面板控制器运行；实际开发必须派发到 Codex SSH 远程项目。导入项目的基础 identity 是 projectId=${JSON.stringif`
  - 新：``本自動化僅在本機作為任務面板控制器執行；實際開發必須派發到 Codex SSH 遠端專案。匯入專案的基礎 identity 是 projectId=${JSON.stringif`
- shared/taskboard-automation.mjs:109
  - 舊：`"先检查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
  - 新：`"先檢查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
- …另 36 處同條目

### 5. `动` → `動`（40 次）

- server/app.mjs:2946
  - 舊：`"Jira 已更新，但 Taskboard 重新同步失败，请手动同步",`
  - 新：`"Jira 已更新，但 Taskboard 重新同步失敗，請手動同步",`
- server/app.mjs:3004
  - 舊：`throw new ApiError(409, "JIRA_ARCHIVE_UNAVAILABLE", "Jira 任务由同步范围自动管理，不能手动归档");`
  - 新：`throw new ApiError(409, "JIRA_ARCHIVE_UNAVAILABLE", "Jira 任務由同步範圍自動管理，不能手動歸檔");`
- server/app.mjs:3023
  - 舊：`throw new ApiError(409, "JIRA_RESTORE_UNAVAILABLE", "Jira 任务由同步范围自动管理，不能手动恢复");`
  - 新：`throw new ApiError(409, "JIRA_RESTORE_UNAVAILABLE", "Jira 任務由同步範圍自動管理，不能手動恢復");`
- server/app.mjs:3023
  - 舊：`throw new ApiError(409, "JIRA_RESTORE_UNAVAILABLE", "Jira 任务由同步范围自动管理，不能手动恢复");`
  - 新：`throw new ApiError(409, "JIRA_RESTORE_UNAVAILABLE", "Jira 任務由同步範圍自動管理，不能手動恢復");`
- shared/taskboard-automation.mjs:100
  - 舊：`"从返回的 todo 中只选择依赖已完成的议题：relations.blockedBy 为空，或其中每个依赖的 status 都严格等于 done。无依赖的 todo 仍可并行处理`
  - 新：`"從返回的 todo 中只選擇依賴已完成的議題：relations.blockedBy 為空，或其中每個依賴的 status 都嚴格等於 done。無依賴的 todo 仍可並行處理`
- shared/taskboard-automation.mjs:101
  - 舊：`"跳过带 ssh-import 标签的议题：它们是历史 SSH 会话的导入记录，不是新工作，认领会重复启动旧会话。所有 todo 都带该标签时本轮直接结束，不改状态、不暂停自动化。`
  - 新：`"跳過帶 ssh-import 標籤的議題：它們是歷史 SSH 會話的匯入記錄，不是新工作，認領會重複啟動舊會話。所有 todo 都帶該標籤時本輪直接結束，不改狀態、不暫停自動化。`
- …另 34 處同條目

### 6. `请` → `請`（34 次）

- server/app.mjs:2012
  - 舊：`"Jira 连接当前仅支持本地数据模式，请先退出云端协作模式",`
  - 新：`"Jira 連線當前僅支援本地資料模式，請先退出雲端協作模式",`
- server/app.mjs:2505
  - 舊：`"请在 Jira 中新建议题，Taskboard 当前只同步已分配给你的任务",`
  - 新：`"請在 Jira 中新建議題，Taskboard 當前只同步已分配給你的任務",`
- server/app.mjs:2921
  - 舊：`throw new ApiError(409, "JIRA_ASSIGNEE_UNAVAILABLE", "请在 Jira 中修改经办人");`
  - 新：`throw new ApiError(409, "JIRA_ASSIGNEE_UNAVAILABLE", "請在 Jira 中修改經辦人");`
- server/app.mjs:2946
  - 舊：`"Jira 已更新，但 Taskboard 重新同步失败，请手动同步",`
  - 新：`"Jira 已更新，但 Taskboard 重新同步失敗，請手動同步",`
- server/jira-integration.mjs:197
  - 舊：`throw new ApiError(400, "JIRA_REDIRECT", "Jira 地址发生重定向，请填写最终访问地址");`
  - 新：`throw new ApiError(400, "JIRA_REDIRECT", "Jira 地址發生重定向，請填寫最終訪問地址");`
- server/jira-integration.mjs:203
  - 舊：``Jira 请求失败（HTTP ${response.status}）`,`
  - 新：``Jira 請求失敗（HTTP ${response.status}）`,`
- …另 28 處同條目

### 7. `后` → `後`（31 次）

- server/jira-integration.mjs:450
  - 舊：`"此任务不属于当前 Jira 连接，请重新同步后再操作",`
  - 新：`"此任務不屬於當前 Jira 連線，請重新同步後再操作",`
- server/jira-integration.mjs:502
  - 舊：`"此任务不属于当前 Jira 连接，请重新同步后再操作",`
  - 新：`"此任務不屬於當前 Jira 連線，請重新同步後再操作",`
- shared/taskboard-automation.mjs:102
  - 舊：`"每次仅处理一个符合依赖条件的 todo：选定后先用 issue get 读取最新议题内容，并用 comment list 读取全部评论。根据描述和最新评论判断是否允许开始；若其中`
  - 新：`"每次僅處理一個符合依賴條件的 todo：選定後先用 issue get 讀取最新議題內容，並用 comment list 讀取全部評論。根據描述和最新評論判斷是否允許開始；若其中`
- shared/taskboard-automation.mjs:102
  - 舊：`"每次仅处理一个符合依赖条件的 todo：选定后先用 issue get 读取最新议题内容，并用 comment list 读取全部评论。根据描述和最新评论判断是否允许开始；若其中`
  - 新：`"每次僅處理一個符合依賴條件的 todo：選定後先用 issue get 讀取最新議題內容，並用 comment list 讀取全部評論。根據描述和最新評論判斷是否允許開始；若其中`
- shared/taskboard-automation.mjs:103
  - 舊：`"完成 issue get 和 comment list 后、移动状态前，必须再次运行 issue get，并复核 relations.blockedBy 仍为空或其中每个依赖的 `
  - 新：`"完成 issue get 和 comment list 後、移動狀態前，必須再次執行 issue get，並複核 relations.blockedBy 仍為空或其中每個依賴的 `
- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`
- …另 25 處同條目

### 8. `删` → `刪`（30 次）

- server/app.mjs:2356
  - 舊：`"Jira 标签目录由同步管理，不能在 Taskboard 中删除",`
  - 新：`"Jira 標籤目錄由同步管理，不能在 Taskboard 中刪除",`
- server/app.mjs:2958
  - 舊：`throw new ApiError(409, "JIRA_DELETE_UNAVAILABLE", "Jira 任务不能从 Taskboard 永久删除");`
  - 新：`throw new ApiError(409, "JIRA_DELETE_UNAVAILABLE", "Jira 任務不能從 Taskboard 永久刪除");`
- web/src/App.tsx:2880
  - 舊：``${task.identifier} 已永久删除。`,`
  - 新：``${task.identifier} 已永久刪除。`,`
- web/src/App.tsx:3345
  - 舊：``已删除项目“${project.name}”`,`
  - 新：``已刪除專案“${project.name}”`,`
- web/src/App.tsx:3985
  - 舊：`<span className="context-menu-label">{text("删除项目", "Delete project")}</span>`
  - 新：`<span className="context-menu-label">{text("刪除專案", "Delete project")}</span>`
- web/src/App.tsx:4076
  - 舊：``删除项目“${pendingProjectDelete.name}”？`,`
  - 新：``刪除專案“${pendingProjectDelete.name}”？`,`
- …另 24 處同條目

### 9. `无` → `無`（28 次）

- server/jira-config.mjs:26
  - 舊：`throw new JiraConfigError("INVALID_JIRA_URL", "Jira 地址无效");`
  - 新：`throw new JiraConfigError("INVALID_JIRA_URL", "Jira 地址無效");`
- server/jira-integration.mjs:184
  - 舊：`timedOut ? "连接 Jira 超时" : "无法连接 Jira，请检查地址和内网连接",`
  - 新：`timedOut ? "連線 Jira 超時" : "無法連線 Jira，請檢查地址和內網連線",`
- server/jira-integration.mjs:210
  - 舊：`throw new ApiError(502, "INVALID_JIRA_RESPONSE", "Jira 返回了无效的 JSON 数据");`
  - 新：`throw new ApiError(502, "INVALID_JIRA_RESPONSE", "Jira 返回了無效的 JSON 資料");`
- shared/taskboard-automation.mjs:100
  - 舊：`"从返回的 todo 中只选择依赖已完成的议题：relations.blockedBy 为空，或其中每个依赖的 status 都严格等于 done。无依赖的 todo 仍可并行处理`
  - 新：`"從返回的 todo 中只選擇依賴已完成的議題：relations.blockedBy 為空，或其中每個依賴的 status 都嚴格等於 done。無依賴的 todo 仍可並行處理`
- shared/taskboard-automation.mjs:109
  - 舊：`"先检查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
  - 新：`"先檢查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
- shared/taskboard-automation.mjs:117
  - 舊：`"使用 Codex wait_threads 等待远程会话时，目标必须使用任务保存的 threadBinding.threadId 和 threadBinding.codexHos`
  - 新：`"使用 Codex wait_threads 等待遠端會話時，目標必須使用任務儲存的 threadBinding.threadId 和 threadBinding.codexHos`
- …另 22 處同條目

### 10. `为` → `為`（27 次）

- server/jira-config.mjs:53
  - 舊：`"Jira 用户名不能为空、不能包含冒号，且不能超过 254 个字符",`
  - 新：`"Jira 使用者名稱不能為空、不能包含冒號，且不能超過 254 個字元",`
- server/jira-config.mjs:59
  - 舊：`"Jira 密码不能为空且不能超过 4096 个字符",`
  - 新：`"Jira 密碼不能為空且不能超過 4096 個字元",`
- server/jira-config.mjs:79
  - 舊：`"Jira 项目名称或 Key 不能为空、不能包含控制字符，且不能超过 128 个字符",`
  - 新：`"Jira 專案名稱或 Key 不能為空、不能包含控制字元，且不能超過 128 個字元",`
- shared/taskboard-automation.mjs:100
  - 舊：`"从返回的 todo 中只选择依赖已完成的议题：relations.blockedBy 为空，或其中每个依赖的 status 都严格等于 done。无依赖的 todo 仍可并行处理`
  - 新：`"從返回的 todo 中只選擇依賴已完成的議題：relations.blockedBy 為空，或其中每個依賴的 status 都嚴格等於 done。無依賴的 todo 仍可並行處理`
- shared/taskboard-automation.mjs:103
  - 舊：`"完成 issue get 和 comment list 后、移动状态前，必须再次运行 issue get，并复核 relations.blockedBy 仍为空或其中每个依赖的 `
  - 新：`"完成 issue get 和 comment list 後、移動狀態前，必須再次執行 issue get，並複核 relations.blockedBy 仍為空或其中每個依賴的 `
- shared/taskboard-automation.mjs:107
  - 舊：``本自动化仅在本机作为任务面板控制器运行；实际开发必须派发到 Codex SSH 远程项目。导入项目的基础 identity 是 projectId=${JSON.stringif`
  - 新：``本自動化僅在本機作為任務面板控制器執行；實際開發必須派發到 Codex SSH 遠端專案。匯入專案的基礎 identity 是 projectId=${JSON.stringif`
- …另 21 處同條目

### 11. `没` → `沒`（27 次）

- server/jira-integration.mjs:379
  - 舊：`"Jira 中没有可映射到该优先级的选项",`
  - 新：`"Jira 中沒有可對映到該優先順序的選項",`
- server/project-summary.mjs:140
  - 舊：`if (!generatedSummary) throw new Error("Codex 没有返回项目总结");`
  - 新：`if (!generatedSummary) throw new Error("Codex 沒有返回專案總結");`
- shared/taskboard-automation.mjs:109
  - 舊：`"先检查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
  - 新：`"先檢查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
- shared/taskboard-automation.mjs:110
  - 舊：``未绑定议题必须先从上述精确远程项目映射解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
  - 新：``未繫結議題必須先從上述精確遠端專案對映解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `
- …另 21 處同條目

### 12. `读` → `讀`（26 次）

- shared/taskboard-automation.mjs:102
  - 舊：`"每次仅处理一个符合依赖条件的 todo：选定后先用 issue get 读取最新议题内容，并用 comment list 读取全部评论。根据描述和最新评论判断是否允许开始；若其中`
  - 新：`"每次僅處理一個符合依賴條件的 todo：選定後先用 issue get 讀取最新議題內容，並用 comment list 讀取全部評論。根據描述和最新評論判斷是否允許開始；若其中`
- shared/taskboard-automation.mjs:102
  - 舊：`"每次仅处理一个符合依赖条件的 todo：选定后先用 issue get 读取最新议题内容，并用 comment list 读取全部评论。根据描述和最新评论判断是否允许开始；若其中`
  - 新：`"每次僅處理一個符合依賴條件的 todo：選定後先用 issue get 讀取最新議題內容，並用 comment list 讀取全部評論。根據描述和最新評論判斷是否允許開始；若其中`
- shared/taskboard-automation.mjs:109
  - 舊：`"先检查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
  - 新：`"先檢查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`
- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:115
  - 舊：`"仅当 send_message_to_thread 成功，或 create_thread 成功返回远程 threadId，才视为远程 worker 已确认。未绑定议题在 crea`
  - 新：`"僅當 send_message_to_thread 成功，或 create_thread 成功返回遠端 threadId，才視為遠端 worker 已確認。未繫結議題在 crea`
- …另 20 處同條目

### 13. `对话` → `對話`（24 次）

- web/src/App.tsx:1860
  - 舊：`: textRef.current("无法在 Codex 中打开新对话。", "Could not open a new conversation in Codex."));`
  - 新：`: textRef.current("無法在 Codex 中開啟新對話。", "Could not open a new conversation in Codex."));`
- web/src/App.tsx:1868
  - 舊：`: textRef.current("无法打开 Codex 对话。", "Could not open the Codex conversation."));`
  - 新：`: textRef.current("無法開啟 Codex 對話。", "Could not open the Codex conversation."));`
- web/src/App.tsx:3132
  - 舊：`"请在 Codex App 中打开该 SSH 远程项目的新对话。",`
  - 新：`"請在 Codex App 中開啟該 SSH 遠端專案的新對話。",`
- web/src/App.tsx:3769
  - 舊：`"让 Codex 检查当前项目目录对应的对话，并整理任务状态。",`
  - 新：`"讓 Codex 檢查當前專案目錄對應的對話，並整理任務狀態。",`
- web/src/App.tsx:3782
  - 舊：`"只检查当前项目目录对应的 Codex 对话。请将其中已完成、处理中和待执行的任务整理并导入当前项目的 Taskboard。",`
  - 新：`"只檢查當前專案目錄對應的 Codex 對話。請將其中已完成、處理中和待執行的任務整理並匯入當前專案的 Taskboard。",`
- web/src/components/AiChat.tsx:1934
  - 舊：`"请先进入一个已映射的项目，再新建对话",`
  - 新：`"請先進入一個已對映的專案，再新建對話",`
- …另 18 處同條目

### 14. `状态` → `狀態`（22 次）

- server/jira-integration.mjs:193
  - 舊：`"Jira 登录失败，请检查用户名、密码、Basic Auth 或 CAPTCHA 状态",`
  - 新：`"Jira 登入失敗，請檢查使用者名稱、密碼、Basic Auth 或 CAPTCHA 狀態",`
- server/jira-integration.mjs:472
  - 舊：`"请分开修改 Jira 状态和其他字段",`
  - 新：`"請分開修改 Jira 狀態和其他欄位",`
- shared/taskboard-automation.mjs:101
  - 舊：`"跳过带 ssh-import 标签的议题：它们是历史 SSH 会话的导入记录，不是新工作，认领会重复启动旧会话。所有 todo 都带该标签时本轮直接结束，不改状态、不暂停自动化。`
  - 新：`"跳過帶 ssh-import 標籤的議題：它們是歷史 SSH 會話的匯入記錄，不是新工作，認領會重複啟動舊會話。所有 todo 都帶該標籤時本輪直接結束，不改狀態、不暫停自動化。`
- shared/taskboard-automation.mjs:102
  - 舊：`"每次仅处理一个符合依赖条件的 todo：选定后先用 issue get 读取最新议题内容，并用 comment list 读取全部评论。根据描述和最新评论判断是否允许开始；若其中`
  - 新：`"每次僅處理一個符合依賴條件的 todo：選定後先用 issue get 讀取最新議題內容，並用 comment list 讀取全部評論。根據描述和最新評論判斷是否允許開始；若其中`
- shared/taskboard-automation.mjs:103
  - 舊：`"完成 issue get 和 comment list 后、移动状态前，必须再次运行 issue get，并复核 relations.blockedBy 仍为空或其中每个依赖的 `
  - 新：`"完成 issue get 和 comment list 後、移動狀態前，必須再次執行 issue get，並複核 relations.blockedBy 仍為空或其中每個依賴的 `
- shared/taskboard-automation.mjs:112
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、绑定身份未变化、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、繫結身份未變化、未歸檔且描述和最新評論未變化時，用最`
- …另 16 處同條目

### 15. `归档` → `歸檔`（20 次）

- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`
- shared/taskboard-automation.mjs:112
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、绑定身份未变化、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、繫結身份未變化、未歸檔且描述和最新評論未變化時，用最`
- shared/taskboard-automation.mjs:112
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、绑定身份未变化、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、繫結身份未變化、未歸檔且描述和最新評論未變化時，用最`
- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:114
  - 舊：`"确认旧会话 stale 后，必须先用 comment add 保存一条历史记录，并同时传 --thread-id、--binding-thread-id、--binding-co`
  - 新：`"確認舊會話 stale 後，必須先用 comment add 儲存一條歷史記錄，並同時傳 --thread-id、--binding-thread-id、--binding-co`
- …另 14 處同條目

### 16. `试` → `試`（20 次）

- shared/taskboard-automation.mjs:112
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、绑定身份未变化、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、繫結身份未變化、未歸檔且描述和最新評論未變化時，用最`
- shared/taskboard-automation.mjs:112
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、绑定身份未变化、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、繫結身份未變化、未歸檔且描述和最新評論未變化時，用最`
- shared/taskboard-automation.mjs:112
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、绑定身份未变化、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、繫結身份未變化、未歸檔且描述和最新評論未變化時，用最`
- shared/taskboard-automation.mjs:116
  - 舊：`"新建远程任务成功后，使用 ownedVersion 和显式 --if-version 再次移动到 in_progress；必须用完整 binding 参数保存 create_th`
  - 新：`"新建遠端任務成功後，使用 ownedVersion 和顯式 --if-version 再次移動到 in_progress；必須用完整 binding 引數儲存 create_th`
- shared/taskboard-automation.mjs:122
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、未绑定其他会话、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、未繫結其他會話、未歸檔且描述和最新評論未變化時，用最`
- shared/taskboard-automation.mjs:122
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、未绑定其他会话、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、未繫結其他會話、未歸檔且描述和最新評論未變化時，用最`
- …另 14 處同條目

### 17. `须` → `須`（20 次）

- server/jira-config.mjs:19
  - 舊：`"Jira 地址必须使用 http 或 https，且不能包含账号、查询参数或片段",`
  - 新：`"Jira 地址必須使用 http 或 https，且不能包含賬號、查詢引數或片段",`
- server/jira-config.mjs:37
  - 舊：`"Jira 地址必须使用 http 或 https，且不能包含账号、查询参数或片段",`
  - 新：`"Jira 地址必須使用 http 或 https，且不能包含賬號、查詢引數或片段",`
- server/jira-config.mjs:68
  - 舊：`throw new JiraConfigError("INVALID_JIRA_PROJECTS", "Jira 项目必须是最多 20 项的数组");`
  - 新：`throw new JiraConfigError("INVALID_JIRA_PROJECTS", "Jira 專案必須是最多 20 項的陣列");`
- server/jira-integration.mjs:413
  - 舊：`"修改 Jira 地址或用户名时必须重新输入密码",`
  - 新：`"修改 Jira 地址或使用者名稱時必須重新輸入密碼",`
- shared/taskboard-automation.mjs:103
  - 舊：`"完成 issue get 和 comment list 后、移动状态前，必须再次运行 issue get，并复核 relations.blockedBy 仍为空或其中每个依赖的 `
  - 新：`"完成 issue get 和 comment list 後、移動狀態前，必須再次執行 issue get，並複核 relations.blockedBy 仍為空或其中每個依賴的 `
- shared/taskboard-automation.mjs:107
  - 舊：``本自动化仅在本机作为任务面板控制器运行；实际开发必须派发到 Codex SSH 远程项目。导入项目的基础 identity 是 projectId=${JSON.stringif`
  - 新：``本自動化僅在本機作為任務面板控制器執行；實際開發必須派發到 Codex SSH 遠端專案。匯入專案的基礎 identity 是 projectId=${JSON.stringif`
- …另 14 處同條目

### 18. `个` → `個`（19 次）

- server/jira-config.mjs:53
  - 舊：`"Jira 用户名不能为空、不能包含冒号，且不能超过 254 个字符",`
  - 新：`"Jira 使用者名稱不能為空、不能包含冒號，且不能超過 254 個字元",`
- server/jira-config.mjs:59
  - 舊：`"Jira 密码不能为空且不能超过 4096 个字符",`
  - 新：`"Jira 密碼不能為空且不能超過 4096 個字元",`
- server/jira-config.mjs:79
  - 舊：`"Jira 项目名称或 Key 不能为空、不能包含控制字符，且不能超过 128 个字符",`
  - 新：`"Jira 專案名稱或 Key 不能為空、不能包含控制字元，且不能超過 128 個字元",`
- server/jira-integration.mjs:351
  - 舊：``Jira 有多个工作流操作可将 ${issueKey} 移到目标状态，请在 Jira 中选择`,`
  - 新：``Jira 有多個工作流操作可將 ${issueKey} 移到目標狀態，請在 Jira 中選擇`,`
- shared/taskboard-automation.mjs:100
  - 舊：`"从返回的 todo 中只选择依赖已完成的议题：relations.blockedBy 为空，或其中每个依赖的 status 都严格等于 done。无依赖的 todo 仍可并行处理`
  - 新：`"從返回的 todo 中只選擇依賴已完成的議題：relations.blockedBy 為空，或其中每個依賴的 status 都嚴格等於 done。無依賴的 todo 仍可並行處理`
- shared/taskboard-automation.mjs:102
  - 舊：`"每次仅处理一个符合依赖条件的 todo：选定后先用 issue get 读取最新议题内容，并用 comment list 读取全部评论。根据描述和最新评论判断是否允许开始；若其中`
  - 新：`"每次僅處理一個符合依賴條件的 todo：選定後先用 issue get 讀取最新議題內容，並用 comment list 讀取全部評論。根據描述和最新評論判斷是否允許開始；若其中`
- …另 13 處同條目

### 19. `添加` → `新增`（19 次）

- web/src/App.tsx:3064
  - 舊：`"目标 SSH worktree 未在保存的主机中添加或映射。",`
  - 新：`"目標 SSH worktree 未在儲存的主機中新增或對映。",`
- web/src/components/AiChat.tsx:3139
  - 舊：`aria-label={text("添加附件", "Add attachment")}`
  - 新：`aria-label={text("新增附件", "Add attachment")}`
- web/src/components/AiChat.tsx:3140
  - 舊：`title={text("添加附件", "Add attachment")}`
  - 新：`title={text("新增附件", "Add attachment")}`
- web/src/components/BoardColumn.tsx:128
  - 舊：`title={text(`添加到${label}`, `Add to ${label}`)}`
  - 新：`title={text(`新增到${label}`, `Add to ${label}`)}`
- web/src/components/IssueRelations.tsx:389
  - 舊：`label={text("添加子议题", "Add sub-issue")}`
  - 新：`label={text("新增子議題", "Add sub-issue")}`
- web/src/components/IssueRelations.tsx:431
  - 舊：`{ type: "blocked_by", field: "blockedBy", chineseLabel: "阻塞于", englishLabel: "Blocked by",`
  - 新：`{ type: "blocked_by", field: "blockedBy", chineseLabel: "阻塞於", englishLabel: "Blocked by",`
- …另 13 處同條目

### 20. `保` → `儲`（18 次）

- shared/taskboard-automation.mjs:107
  - 舊：``本自动化仅在本机作为任务面板控制器运行；实际开发必须派发到 Codex SSH 远程项目。导入项目的基础 identity 是 projectId=${JSON.stringif`
  - 新：``本自動化僅在本機作為任務面板控制器執行；實際開發必須派發到 Codex SSH 遠端專案。匯入專案的基礎 identity 是 projectId=${JSON.stringif`
- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`
- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:114
  - 舊：`"确认旧会话 stale 后，必须先用 comment add 保存一条历史记录，并同时传 --thread-id、--binding-thread-id、--binding-co`
  - 新：`"確認舊會話 stale 後，必須先用 comment add 儲存一條歷史記錄，並同時傳 --thread-id、--binding-thread-id、--binding-co`
- shared/taskboard-automation.mjs:116
  - 舊：`"新建远程任务成功后，使用 ownedVersion 和显式 --if-version 再次移动到 in_progress；必须用完整 binding 参数保存 create_th`
  - 新：`"新建遠端任務成功後，使用 ownedVersion 和顯式 --if-version 再次移動到 in_progress；必須用完整 binding 引數儲存 create_th`
- shared/taskboard-automation.mjs:117
  - 舊：`"使用 Codex wait_threads 等待远程会话时，目标必须使用任务保存的 threadBinding.threadId 和 threadBinding.codexHos`
  - 新：`"使用 Codex wait_threads 等待遠端會話時，目標必須使用任務儲存的 threadBinding.threadId 和 threadBinding.codexHos`
- …另 12 處同條目

### 21. `处` → `處`（18 次）

- server/project-summary.mjs:10
  - 舊：`in_progress: "处理中",`
  - 新：`in_progress: "處理中",`
- shared/taskboard-automation.mjs:100
  - 舊：`"从返回的 todo 中只选择依赖已完成的议题：relations.blockedBy 为空，或其中每个依赖的 status 都严格等于 done。无依赖的 todo 仍可并行处理`
  - 新：`"從返回的 todo 中只選擇依賴已完成的議題：relations.blockedBy 為空，或其中每個依賴的 status 都嚴格等於 done。無依賴的 todo 仍可並行處理`
- shared/taskboard-automation.mjs:115
  - 舊：`"仅当 send_message_to_thread 成功，或 create_thread 成功返回远程 threadId，才视为远程 worker 已确认。未绑定议题在 crea`
  - 新：`"僅當 send_message_to_thread 成功，或 create_thread 成功返回遠端 threadId，才視為遠端 worker 已確認。未繫結議題在 crea`
- shared/taskboard-automation.mjs:132
  - 舊：``本次处理或交接后，再次运行 ${taskctlCommand} issue list --project ${request.taskboardProjectId} --stat`
  - 新：``本次處理或交接後，再次執行 ${taskctlCommand} issue list --project ${request.taskboardProjectId} --stat`
- web/src/App.tsx:3714
  - 舊：`<div><strong>{text("任务面板需要处理", "Taskboard needs attention")}</strong><p>{actionErrorText ?`
  - 新：`<div><strong>{text("任務面板需要處理", "Taskboard needs attention")}</strong><p>{actionErrorText ?`
- web/src/App.tsx:3782
  - 舊：`"只检查当前项目目录对应的 Codex 对话。请将其中已完成、处理中和待执行的任务整理并导入当前项目的 Taskboard。",`
  - 新：`"只檢查當前專案目錄對應的 Codex 對話。請將其中已完成、處理中和待執行的任務整理並匯入當前專案的 Taskboard。",`
- …另 12 處同條目

### 22. `显` → `顯`（18 次）

- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`
- shared/taskboard-automation.mjs:115
  - 舊：`"仅当 send_message_to_thread 成功，或 create_thread 成功返回远程 threadId，才视为远程 worker 已确认。未绑定议题在 crea`
  - 新：`"僅當 send_message_to_thread 成功，或 create_thread 成功返回遠端 threadId，才視為遠端 worker 已確認。未繫結議題在 crea`
- shared/taskboard-automation.mjs:116
  - 舊：`"新建远程任务成功后，使用 ownedVersion 和显式 --if-version 再次移动到 in_progress；必须用完整 binding 参数保存 create_th`
  - 新：`"新建遠端任務成功後，使用 ownedVersion 和顯式 --if-version 再次移動到 in_progress；必須用完整 binding 引數儲存 create_th`
- shared/taskboard-automation.mjs:116
  - 舊：`"新建远程任务成功后，使用 ownedVersion 和显式 --if-version 再次移动到 in_progress；必须用完整 binding 参数保存 create_th`
  - 新：`"新建遠端任務成功後，使用 ownedVersion 和顯式 --if-version 再次移動到 in_progress；必須用完整 binding 引數儲存 create_th`
- shared/taskboard-automation.mjs:117
  - 舊：`"使用 Codex wait_threads 等待远程会话时，目标必须使用任务保存的 threadBinding.threadId 和 threadBinding.codexHos`
  - 新：`"使用 Codex wait_threads 等待遠端會話時，目標必須使用任務儲存的 threadBinding.threadId 和 threadBinding.codexHos`
- shared/taskboard-automation.mjs:117
  - 舊：`"使用 Codex wait_threads 等待远程会话时，目标必须使用任务保存的 threadBinding.threadId 和 threadBinding.codexHos`
  - 新：`"使用 Codex wait_threads 等待遠端會話時，目標必須使用任務儲存的 threadBinding.threadId 和 threadBinding.codexHos`
- …另 12 處同條目

### 23. `复制` → `複製`（17 次）

- web/src/App.tsx:2988
  - 舊：`text(`${label} 恢复命令已复制。`, `${label} resume command copied.`),`
  - 新：`text(`${label} 恢復命令已複製。`, `${label} resume command copied.`),`
- web/src/components/DescriptionDocument.tsx:79
  - 舊：`aria-label={text("复制路径", "Copy path")}`
  - 新：`aria-label={text("複製路徑", "Copy path")}`
- web/src/components/DescriptionDocument.tsx:89
  - 舊：`<span className="attachment-action-tooltip" role="tooltip">{text("复制路径", "Copy path")}</sp`
  - 新：`<span className="attachment-action-tooltip" role="tooltip">{text("複製路徑", "Copy path")}</sp`
- web/src/components/TaskContextMenu.tsx:384
  - 舊：`label={text("复制", "Copy")}`
  - 新：`label={text("複製", "Copy")}`
- web/src/components/TaskContextMenu.tsx:397
  - 舊：`text(`${displayIdentifier} 已复制。`, `${displayIdentifier} copied.`),`
  - 新：`text(`${displayIdentifier} 已複製。`, `${displayIdentifier} copied.`),`
- web/src/components/TaskContextMenu.tsx:404
  - 舊：`text("议题标题已复制。", "Issue title copied."),`
  - 新：`text("議題標題已複製。", "Issue title copied."),`
- …另 11 處同條目

### 24. `执` → `執`（17 次）

- shared/taskboard-automation.mjs:102
  - 舊：`"每次仅处理一个符合依赖条件的 todo：选定后先用 issue get 读取最新议题内容，并用 comment list 读取全部评论。根据描述和最新评论判断是否允许开始；若其中`
  - 新：`"每次僅處理一個符合依賴條件的 todo：選定後先用 issue get 讀取最新議題內容，並用 comment list 讀取全部評論。根據描述和最新評論判斷是否允許開始；若其中`
- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:114
  - 舊：`"确认旧会话 stale 后，必须先用 comment add 保存一条历史记录，并同时传 --thread-id、--binding-thread-id、--binding-co`
  - 新：`"確認舊會話 stale 後，必須先用 comment add 儲存一條歷史記錄，並同時傳 --thread-id、--binding-thread-id、--binding-co`
- shared/taskboard-automation.mjs:117
  - 舊：`"使用 Codex wait_threads 等待远程会话时，目标必须使用任务保存的 threadBinding.threadId 和 threadBinding.codexHos`
  - 新：`"使用 Codex wait_threads 等待遠端會話時，目標必須使用任務儲存的 threadBinding.threadId 和 threadBinding.codexHos`
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `
- …另 11 處同條目

### 25. `时` → `時`（17 次）

- server/jira-integration.mjs:184
  - 舊：`timedOut ? "连接 Jira 超时" : "无法连接 Jira，请检查地址和内网连接",`
  - 新：`timedOut ? "連線 Jira 超時" : "無法連線 Jira，請檢查地址和內網連線",`
- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`
- shared/taskboard-automation.mjs:112
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、绑定身份未变化、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、繫結身份未變化、未歸檔且描述和最新評論未變化時，用最`
- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:114
  - 舊：`"确认旧会话 stale 后，必须先用 comment add 保存一条历史记录，并同时传 --thread-id、--binding-thread-id、--binding-co`
  - 新：`"確認舊會話 stale 後，必須先用 comment add 儲存一條歷史記錄，並同時傳 --thread-id、--binding-thread-id、--binding-co`
- …另 11 處同條目

### 26. `认领` → `認領`（17 次）

- shared/taskboard-automation.mjs:110
  - 舊：``未绑定议题必须先从上述精确远程项目映射解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
  - 新：``未繫結議題必須先從上述精確遠端專案對映解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`
- shared/taskboard-automation.mjs:112
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、绑定身份未变化、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、繫結身份未變化、未歸檔且描述和最新評論未變化時，用最`
- shared/taskboard-automation.mjs:112
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、绑定身份未变化、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、繫結身份未變化、未歸檔且描述和最新評論未變化時，用最`
- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- …另 11 處同條目

### 27. `评论` → `評論`（17 次）

- shared/task-records.mjs:6
  - 舊：`if (!firstLine) return "评论";`
  - 新：`if (!firstLine) return "評論";`
- shared/taskboard-automation.mjs:102
  - 舊：`"每次仅处理一个符合依赖条件的 todo：选定后先用 issue get 读取最新议题内容，并用 comment list 读取全部评论。根据描述和最新评论判断是否允许开始；若其中`
  - 新：`"每次僅處理一個符合依賴條件的 todo：選定後先用 issue get 讀取最新議題內容，並用 comment list 讀取全部評論。根據描述和最新評論判斷是否允許開始；若其中`
- shared/taskboard-automation.mjs:102
  - 舊：`"每次仅处理一个符合依赖条件的 todo：选定后先用 issue get 读取最新议题内容，并用 comment list 读取全部评论。根据描述和最新评论判断是否允许开始；若其中`
  - 新：`"每次僅處理一個符合依賴條件的 todo：選定後先用 issue get 讀取最新議題內容，並用 comment list 讀取全部評論。根據描述和最新評論判斷是否允許開始；若其中`
- shared/taskboard-automation.mjs:102
  - 舊：`"每次仅处理一个符合依赖条件的 todo：选定后先用 issue get 读取最新议题内容，并用 comment list 读取全部评论。根据描述和最新评论判断是否允许开始；若其中`
  - 新：`"每次僅處理一個符合依賴條件的 todo：選定後先用 issue get 讀取最新議題內容，並用 comment list 讀取全部評論。根據描述和最新評論判斷是否允許開始；若其中`
- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`
- shared/taskboard-automation.mjs:112
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、绑定身份未变化、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、繫結身份未變化、未歸檔且描述和最新評論未變化時，用最`
- …另 11 處同條目

### 28. `打开` → `開啟`（16 次）

- shared/taskboard-automation.mjs:100
  - 舊：`"从返回的 todo 中只选择依赖已完成的议题：relations.blockedBy 为空，或其中每个依赖的 status 都严格等于 done。无依赖的 todo 仍可并行处理`
  - 新：`"從返回的 todo 中只選擇依賴已完成的議題：relations.blockedBy 為空，或其中每個依賴的 status 都嚴格等於 done。無依賴的 todo 仍可並行處理`
- shared/taskboard-automation.mjs:109
  - 舊：`"先检查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
  - 新：`"先檢查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
- shared/taskboard-automation.mjs:130
  - 舊：``开始时先运行 ${taskctlCommand} issue list --project ${request.taskboardProjectId} --status todo`
  - 新：``開始時先執行 ${taskctlCommand} issue list --project ${request.taskboardProjectId} --status todo`
- web/src/App.tsx:1860
  - 舊：`: textRef.current("无法在 Codex 中打开新对话。", "Could not open a new conversation in Codex."));`
  - 新：`: textRef.current("無法在 Codex 中開啟新對話。", "Could not open a new conversation in Codex."));`
- web/src/App.tsx:1868
  - 舊：`: textRef.current("无法打开 Codex 对话。", "Could not open the Codex conversation."));`
  - 新：`: textRef.current("無法開啟 Codex 對話。", "Could not open the Codex conversation."));`
- web/src/App.tsx:3701
  - 舊：`: text("打开其他任务", "Open other issues")}`
  - 新：`: text("開啟其他任務", "Open other issues")}`
- …另 10 處同條目

### 29. `级` → `順序`（16 次）

- server/jira-integration.mjs:379
  - 舊：`"Jira 中没有可映射到该优先级的选项",`
  - 新：`"Jira 中沒有可對映到該優先順序的選項",`
- web/src/components/DashboardView.tsx:803
  - 舊：`<header><span>{text("优先级", "Priority")}</span></header>`
  - 新：`<header><span>{text("優先順序", "Priority")}</span></header>`
- web/src/components/IssueListView.tsx:111
  - 舊：`ariaLabel={text(`${displayIdentifier} 优先级`, `${displayIdentifier} priority`)}`
  - 新：`ariaLabel={text(`${displayIdentifier} 優先順序`, `${displayIdentifier} priority`)}`
- web/src/components/TaskCard.tsx:313
  - 舊：`ariaLabel={text(`${displayIdentifier} 优先级`, `${displayIdentifier} priority`)}`
  - 新：`ariaLabel={text(`${displayIdentifier} 優先順序`, `${displayIdentifier} priority`)}`
- web/src/components/TaskCard.tsx:315
  - 舊：``优先级：${taskPriorityLabel(language, task.priority)}`,`
  - 新：``優先順序：${taskPriorityLabel(language, task.priority)}`,`
- web/src/components/TaskContextMenu.tsx:293
  - 舊：`label={text("优先级", "Priority")}`
  - 新：`label={text("優先順序", "Priority")}`
- …另 10 處同條目

### 30. `设置` → `設定`（16 次）

- web/src/App.tsx:3519
  - 舊：`? text("Jira 设置", "Jira settings")`
  - 新：`? text("Jira 設定", "Jira settings")`
- web/src/components/BoardCardDisplayMenu.tsx:175
  - 舊：`aria-label={text("显示设置", "Display settings")}`
  - 新：`aria-label={text("顯示設定", "Display settings")}`
- web/src/components/BoardCardDisplayMenu.tsx:179
  - 舊：`<strong>{text("显示设置", "Display settings")}</strong>`
  - 新：`<strong>{text("顯示設定", "Display settings")}</strong>`
- web/src/components/BoardCardDisplayMenu.tsx:229
  - 舊：`<span>{text("更多显示设置", "More display settings")}</span>`
  - 新：`<span>{text("更多顯示設定", "More display settings")}</span>`
- web/src/components/BoardCardDisplayMenu.tsx:250
  - 舊：`<h2 id="display-settings-title">{text("更多显示设置", "More display settings")}</h2>`
  - 新：`<h2 id="display-settings-title">{text("更多顯示設定", "More display settings")}</h2>`
- web/src/components/BoardCardDisplayMenu.tsx:255
  - 舊：`aria-label={text("关闭显示设置", "Close display settings")}`
  - 新：`aria-label={text("關閉顯示設定", "Close display settings")}`
- …另 10 處同條目

### 31. `轮` → `輪`（16 次）

- shared/taskboard-automation.mjs:100
  - 舊：`"从返回的 todo 中只选择依赖已完成的议题：relations.blockedBy 为空，或其中每个依赖的 status 都严格等于 done。无依赖的 todo 仍可并行处理`
  - 新：`"從返回的 todo 中只選擇依賴已完成的議題：relations.blockedBy 為空，或其中每個依賴的 status 都嚴格等於 done。無依賴的 todo 仍可並行處理`
- shared/taskboard-automation.mjs:101
  - 舊：`"跳过带 ssh-import 标签的议题：它们是历史 SSH 会话的导入记录，不是新工作，认领会重复启动旧会话。所有 todo 都带该标签时本轮直接结束，不改状态、不暂停自动化。`
  - 新：`"跳過帶 ssh-import 標籤的議題：它們是歷史 SSH 會話的匯入記錄，不是新工作，認領會重複啟動舊會話。所有 todo 都帶該標籤時本輪直接結束，不改狀態、不暫停自動化。`
- shared/taskboard-automation.mjs:103
  - 舊：`"完成 issue get 和 comment list 后、移动状态前，必须再次运行 issue get，并复核 relations.blockedBy 仍为空或其中每个依赖的 `
  - 新：`"完成 issue get 和 comment list 後、移動狀態前，必須再次執行 issue get，並複核 relations.blockedBy 仍為空或其中每個依賴的 `
- shared/taskboard-automation.mjs:110
  - 舊：``未绑定议题必须先从上述精确远程项目映射解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
  - 新：``未繫結議題必須先從上述精確遠端專案對映解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`
- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`
- …另 10 處同條目

### 32. `写` → `寫`（15 次）

- server/jira-integration.mjs:197
  - 舊：`throw new ApiError(400, "JIRA_REDIRECT", "Jira 地址发生重定向，请填写最终访问地址");`
  - 新：`throw new ApiError(400, "JIRA_REDIRECT", "Jira 地址發生重定向，請填寫最終訪問地址");`
- server/project-summary.mjs:41
  - 舊：`"你是 Codex。请根据下面的任务面板快照，为项目负责人写一段项目总结。",`
  - 新：`"你是 Codex。請根據下面的任務面板快照，為專案負責人寫一段專案總結。",`
- shared/taskboard-automation.mjs:102
  - 舊：`"每次仅处理一个符合依赖条件的 todo：选定后先用 issue get 读取最新议题内容，并用 comment list 读取全部评论。根据描述和最新评论判断是否允许开始；若其中`
  - 新：`"每次僅處理一個符合依賴條件的 todo：選定後先用 issue get 讀取最新議題內容，並用 comment list 讀取全部評論。根據描述和最新評論判斷是否允許開始；若其中`
- shared/taskboard-automation.mjs:110
  - 舊：``未绑定议题必须先从上述精确远程项目映射解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
  - 新：``未繫結議題必須先從上述精確遠端專案對映解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`
- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`
- …另 9 處同條目

### 33. `败` → `敗`（15 次）

- server/app.mjs:2946
  - 舊：`"Jira 已更新，但 Taskboard 重新同步失败，请手动同步",`
  - 新：`"Jira 已更新，但 Taskboard 重新同步失敗，請手動同步",`
- server/jira-integration.mjs:193
  - 舊：`"Jira 登录失败，请检查用户名、密码、Basic Auth 或 CAPTCHA 状态",`
  - 新：`"Jira 登入失敗，請檢查使用者名稱、密碼、Basic Auth 或 CAPTCHA 狀態",`
- server/jira-integration.mjs:203
  - 舊：``Jira 请求失败（HTTP ${response.status}）`,`
  - 新：``Jira 請求失敗（HTTP ${response.status}）`,`
- server/project-summary.mjs:131
  - 舊：`terminalError = String(event.error?.message ?? event.message ?? "Codex 生成失败");`
  - 新：`terminalError = String(event.error?.message ?? event.message ?? "Codex 生成失敗");`
- shared/taskboard-automation.mjs:112
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、绑定身份未变化、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、繫結身份未變化、未歸檔且描述和最新評論未變化時，用最`
- shared/taskboard-automation.mjs:114
  - 舊：`"确认旧会话 stale 后，必须先用 comment add 保存一条历史记录，并同时传 --thread-id、--binding-thread-id、--binding-co`
  - 新：`"確認舊會話 stale 後，必須先用 comment add 儲存一條歷史記錄，並同時傳 --thread-id、--binding-thread-id、--binding-co`
- …另 9 處同條目

### 34. `优` → `優`（14 次）

- web/src/components/DashboardView.tsx:803
  - 舊：`<header><span>{text("优先级", "Priority")}</span></header>`
  - 新：`<header><span>{text("優先順序", "Priority")}</span></header>`
- web/src/components/IssueListView.tsx:111
  - 舊：`ariaLabel={text(`${displayIdentifier} 优先级`, `${displayIdentifier} priority`)}`
  - 新：`ariaLabel={text(`${displayIdentifier} 優先順序`, `${displayIdentifier} priority`)}`
- web/src/components/TaskCard.tsx:313
  - 舊：`ariaLabel={text(`${displayIdentifier} 优先级`, `${displayIdentifier} priority`)}`
  - 新：`ariaLabel={text(`${displayIdentifier} 優先順序`, `${displayIdentifier} priority`)}`
- web/src/components/TaskCard.tsx:315
  - 舊：``优先级：${taskPriorityLabel(language, task.priority)}`,`
  - 新：``優先順序：${taskPriorityLabel(language, task.priority)}`,`
- web/src/components/TaskContextMenu.tsx:293
  - 舊：`label={text("优先级", "Priority")}`
  - 新：`label={text("優先順序", "Priority")}`
- web/src/components/TaskDetail.tsx:230
  - 舊：`priority: ["优先级", "priority"],`
  - 新：`priority: ["優先順序", "priority"],`
- …另 8 處同條目

### 35. `标签` → `標籤`（14 次）

- server/app.mjs:2356
  - 舊：`"Jira 标签目录由同步管理，不能在 Taskboard 中删除",`
  - 新：`"Jira 標籤目錄由同步管理，不能在 Taskboard 中刪除",`
- shared/taskboard-automation.mjs:101
  - 舊：`"跳过带 ssh-import 标签的议题：它们是历史 SSH 会话的导入记录，不是新工作，认领会重复启动旧会话。所有 todo 都带该标签时本轮直接结束，不改状态、不暂停自动化。`
  - 新：`"跳過帶 ssh-import 標籤的議題：它們是歷史 SSH 會話的匯入記錄，不是新工作，認領會重複啟動舊會話。所有 todo 都帶該標籤時本輪直接結束，不改狀態、不暫停自動化。`
- web/src/components/DashboardView.tsx:989
  - 舊：`<header><span>{text("标签分布", "Label distribution")} {Math.min(12, labelCounts.length)}</spa`
  - 新：`<header><span>{text("標籤分佈", "Label distribution")} {Math.min(12, labelCounts.length)}</spa`
- web/src/components/LabelPicker.tsx:42
  - 舊：`const resolvedPlaceholder = placeholder ?? text("标签", "Labels");`
  - 新：`const resolvedPlaceholder = placeholder ?? text("標籤", "Labels");`
- web/src/components/LabelPicker.tsx:155
  - 舊：`<div className="label-options" role="listbox" aria-label={text("可用标签", "Available labels")`
  - 新：`<div className="label-options" role="listbox" aria-label={text("可用標籤", "Available labels")`
- web/src/components/LabelPicker.tsx:176
  - 舊：`aria-label={text(`删除标签 ${presentation.name}`, `Delete label ${presentation.name}`)}`
  - 新：`aria-label={text(`刪除標籤 ${presentation.name}`, `Delete label ${presentation.name}`)}`
- …另 8 處同條目

### 36. `确认` → `確認`（14 次）

- server/project-summary.mjs:11
  - 舊：`in_review: "等你确认",`
  - 新：`in_review: "等你確認",`
- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`
- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:115
  - 舊：`"仅当 send_message_to_thread 成功，或 create_thread 成功返回远程 threadId，才视为远程 worker 已确认。未绑定议题在 crea`
  - 新：`"僅當 send_message_to_thread 成功，或 create_thread 成功返回遠端 threadId，才視為遠端 worker 已確認。未繫結議題在 crea`
- shared/taskboard-automation.mjs:121
  - 舊：``确认允许开始后，只有 threadId 和 threadBinding 都为空且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前认领。认领必须使用刚读取的 ve`
  - 新：``確認允許開始後，只有 threadId 和 threadBinding 都為空且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前認領。認領必須使用剛讀取的 v`
- …另 8 處同條目

### 37. `复` → `復`（13 次）

- server/app.mjs:3023
  - 舊：`throw new ApiError(409, "JIRA_RESTORE_UNAVAILABLE", "Jira 任务由同步范围自动管理，不能手动恢复");`
  - 新：`throw new ApiError(409, "JIRA_RESTORE_UNAVAILABLE", "Jira 任務由同步範圍自動管理，不能手動恢復");`
- web/src/App.tsx:2854
  - 舊：``${restored.identifier} 已恢复。`,`
  - 新：``${restored.identifier} 已恢復。`,`
- web/src/App.tsx:2988
  - 舊：`text(`${label} 恢复命令已复制。`, `${label} resume command copied.`),`
  - 新：`text(`${label} 恢復命令已複製。`, `${label} resume command copied.`),`
- web/src/App.tsx:4080
  - 舊：`"仅空项目可以删除。删除后无法恢复。",`
  - 新：`"僅空專案可以刪除。刪除後無法恢復。",`
- web/src/components/OtherTasksPanel.tsx:60
  - 舊：`{restoring ? text("恢复中…", "Restoring…") : text("恢复", "Restore")}`
  - 新：`{restoring ? text("恢復中…", "Restoring…") : text("恢復", "Restore")}`
- web/src/components/OtherTasksPanel.tsx:60
  - 舊：`{restoring ? text("恢复中…", "Restoring…") : text("恢复", "Restore")}`
  - 新：`{restoring ? text("恢復中…", "Restoring…") : text("恢復", "Restore")}`
- …另 7 處同條目

### 38. `暂` → `暫`（13 次）

- shared/taskboard-automation.mjs:100
  - 舊：`"从返回的 todo 中只选择依赖已完成的议题：relations.blockedBy 为空，或其中每个依赖的 status 都严格等于 done。无依赖的 todo 仍可并行处理`
  - 新：`"從返回的 todo 中只選擇依賴已完成的議題：relations.blockedBy 為空，或其中每個依賴的 status 都嚴格等於 done。無依賴的 todo 仍可並行處理`
- shared/taskboard-automation.mjs:101
  - 舊：`"跳过带 ssh-import 标签的议题：它们是历史 SSH 会话的导入记录，不是新工作，认领会重复启动旧会话。所有 todo 都带该标签时本轮直接结束，不改状态、不暂停自动化。`
  - 新：`"跳過帶 ssh-import 標籤的議題：它們是歷史 SSH 會話的匯入記錄，不是新工作，認領會重複啟動舊會話。所有 todo 都帶該標籤時本輪直接結束，不改狀態、不暫停自動化。`
- shared/taskboard-automation.mjs:102
  - 舊：`"每次仅处理一个符合依赖条件的 todo：选定后先用 issue get 读取最新议题内容，并用 comment list 读取全部评论。根据描述和最新评论判断是否允许开始；若其中`
  - 新：`"每次僅處理一個符合依賴條件的 todo：選定後先用 issue get 讀取最新議題內容，並用 comment list 讀取全部評論。根據描述和最新評論判斷是否允許開始；若其中`
- shared/taskboard-automation.mjs:103
  - 舊：`"完成 issue get 和 comment list 后、移动状态前，必须再次运行 issue get，并复核 relations.blockedBy 仍为空或其中每个依赖的 `
  - 新：`"完成 issue get 和 comment list 後、移動狀態前，必須再次執行 issue get，並複核 relations.blockedBy 仍為空或其中每個依賴的 `
- web/src/components/ProjectAutomationMenu.tsx:95
  - 舊：`? text("已暂停", "Paused")`
  - 新：`? text("已暫停", "Paused")`
- web/src/components/ProjectAutomationMenu.tsx:97
  - 舊：`? text("额度暂停", "Paused by quota")`
  - 新：`? text("額度暫停", "Paused by quota")`
- …另 7 處同條目

### 39. `进` → `進`（13 次）

- server/project-summary.mjs:42
  - 舊：`"要求：只输出一段 60 至 120 字的简体中文；直接说明当前进展、主要风险或阻碍、下一步重点；不要使用标题、列表或 Markdown；不要调用工具。",`
  - 新：`"要求：只輸出一段 60 至 120 字的簡體中文；直接說明當前進展、主要風險或阻礙、下一步重點；不要使用標題、列表或 Markdown；不要呼叫工具。",`
- shared/domain.mjs:22
  - 舊：`"改进",`
  - 新：`"改進",`
- shared/taskboard-automation.mjs:114
  - 舊：`"确认旧会话 stale 后，必须先用 comment add 保存一条历史记录，并同时传 --thread-id、--binding-thread-id、--binding-co`
  - 新：`"確認舊會話 stale 後，必須先用 comment add 儲存一條歷史記錄，並同時傳 --thread-id、--binding-thread-id、--binding-co`
- web/src/components/AiChat.tsx:1934
  - 舊：`"请先进入一个已映射的项目，再新建对话",`
  - 新：`"請先進入一個已對映的專案，再新建對話",`
- web/src/components/AiChat.tsx:1960
  - 舊：`"请先进入一个已映射的项目，再新建对话",`
  - 新：`"請先進入一個已對映的專案，再新建對話",`
- web/src/components/AiChat.tsx:2808
  - 舊：`: text("请先进入项目", "Open a project first")}`
  - 新：`: text("請先進入專案", "Open a project first")}`
- …另 7 處同條目

### 40. `运` → `執`（12 次）

- shared/taskboard-automation.mjs:103
  - 舊：`"完成 issue get 和 comment list 后、移动状态前，必须再次运行 issue get，并复核 relations.blockedBy 仍为空或其中每个依赖的 `
  - 新：`"完成 issue get 和 comment list 後、移動狀態前，必須再次執行 issue get，並複核 relations.blockedBy 仍為空或其中每個依賴的 `
- shared/taskboard-automation.mjs:107
  - 舊：``本自动化仅在本机作为任务面板控制器运行；实际开发必须派发到 Codex SSH 远程项目。导入项目的基础 identity 是 projectId=${JSON.stringif`
  - 新：``本自動化僅在本機作為任務面板控制器執行；實際開發必須派發到 Codex SSH 遠端專案。匯入專案的基礎 identity 是 projectId=${JSON.stringif`
- shared/taskboard-automation.mjs:112
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、绑定身份未变化、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、繫結身份未變化、未歸檔且描述和最新評論未變化時，用最`
- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:122
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、未绑定其他会话、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、未繫結其他會話、未歸檔且描述和最新評論未變化時，用最`
- shared/taskboard-automation.mjs:130
  - 舊：``开始时先运行 ${taskctlCommand} issue list --project ${request.taskboardProjectId} --status todo`
  - 新：``開始時先執行 ${taskctlCommand} issue list --project ${request.taskboardProjectId} --status todo`
- …另 6 處同條目

### 41. `变` → `變`（11 次）

- shared/taskboard-automation.mjs:112
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、绑定身份未变化、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、繫結身份未變化、未歸檔且描述和最新評論未變化時，用最`
- shared/taskboard-automation.mjs:112
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、绑定身份未变化、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、繫結身份未變化、未歸檔且描述和最新評論未變化時，用最`
- shared/taskboard-automation.mjs:112
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、绑定身份未变化、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、繫結身份未變化、未歸檔且描述和最新評論未變化時，用最`
- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:114
  - 舊：`"确认旧会话 stale 后，必须先用 comment add 保存一条历史记录，并同时传 --thread-id、--binding-thread-id、--binding-co`
  - 新：`"確認舊會話 stale 後，必須先用 comment add 儲存一條歷史記錄，並同時傳 --thread-id、--binding-thread-id、--binding-co`
- …另 5 處同條目

### 42. `开` → `開`（11 次）

- server/jira-integration.mjs:472
  - 舊：`"请分开修改 Jira 状态和其他字段",`
  - 新：`"請分開修改 Jira 狀態和其他欄位",`
- shared/taskboard-automation.mjs:130
  - 舊：``开始时先运行 ${taskctlCommand} issue list --project ${request.taskboardProjectId} --status todo`
  - 新：``開始時先執行 ${taskctlCommand} issue list --project ${request.taskboardProjectId} --status todo`
- web/src/App.tsx:3405
  - 舊：`aria-label={text("展开 Codex 侧边栏", "Expand Codex sidebar")}`
  - 新：`aria-label={text("展開 Codex 側邊欄", "Expand Codex sidebar")}`
- web/src/components/AiChat.tsx:2918
  - 舊：`? text("在当前项目中开始对话", "Start a chat in the current project")`
  - 新：`? text("在當前專案中開始對話", "Start a chat in the current project")`
- web/src/components/DashboardView.tsx:345
  - 舊：`<span className="tone-started"><i />{text("已开始", "Started")} <strong>{progressData.started`
  - 新：`<span className="tone-started"><i />{text("已開始", "Started")} <strong>{progressData.started`
- web/src/components/DashboardView.tsx:355
  - 舊：``项目累计进度：范围 ${progressData.scope}，已开始 ${progressData.started}，已完成 ${progressData.completed}`
  - 新：``專案累計進度：範圍 ${progressData.scope}，已開始 ${progressData.started}，已完成 ${progressData.completed}`
- …另 5 處同條目

### 43. `户` → `者`（11 次）

- server/app.mjs:411
  - 舊：`return { type: "user", id: "local-user", name: "本地用户", avatarUrl: null };`
  - 新：`return { type: "user", id: "local-user", name: "本機使用者", avatarUrl: null };`
- server/database.mjs:298
  - 舊：`creator_name TEXT NOT NULL DEFAULT '本地用户',`
  - 新：`creator_name TEXT NOT NULL DEFAULT '本機使用者',`
- server/database.mjs:302
  - 舊：`assignee_name TEXT NOT NULL DEFAULT '本地用户',`
  - 新：`assignee_name TEXT NOT NULL DEFAULT '本機使用者',`
- server/database.mjs:548
  - 舊：`this.database.exec("ALTER TABLE tasks ADD COLUMN creator_name TEXT NOT NULL DEFAULT '本地用户'`
  - 新：`this.database.exec("ALTER TABLE tasks ADD COLUMN creator_name TEXT NOT NULL DEFAULT '本機使用者`
- server/jira-config.mjs:53
  - 舊：`"Jira 用户名不能为空、不能包含冒号，且不能超过 254 个字符",`
  - 新：`"Jira 使用者名稱不能為空、不能包含冒號，且不能超過 254 個字元",`
- server/jira-integration.mjs:193
  - 舊：`"Jira 登录失败，请检查用户名、密码、Basic Auth 或 CAPTCHA 状态",`
  - 新：`"Jira 登入失敗，請檢查使用者名稱、密碼、Basic Auth 或 CAPTCHA 狀態",`
- …另 5 處同條目

### 44. `绑定` → `繫結`（11 次）

- shared/taskboard-automation.mjs:109
  - 舊：`"先检查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
  - 新：`"先檢查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
- shared/taskboard-automation.mjs:109
  - 舊：`"先检查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
  - 新：`"先檢查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`
- shared/taskboard-automation.mjs:112
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、绑定身份未变化、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、繫結身份未變化、未歸檔且描述和最新評論未變化時，用最`
- shared/taskboard-automation.mjs:112
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、绑定身份未变化、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、繫結身份未變化、未歸檔且描述和最新評論未變化時，用最`
- shared/taskboard-automation.mjs:122
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、未绑定其他会话、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、未繫結其他會話、未歸檔且描述和最新評論未變化時，用最`
- …另 5 處同條目

### 45. `结` → `結`（11 次）

- shared/taskboard-automation.mjs:100
  - 舊：`"从返回的 todo 中只选择依赖已完成的议题：relations.blockedBy 为空，或其中每个依赖的 status 都严格等于 done。无依赖的 todo 仍可并行处理`
  - 新：`"從返回的 todo 中只選擇依賴已完成的議題：relations.blockedBy 為空，或其中每個依賴的 status 都嚴格等於 done。無依賴的 todo 仍可並行處理`
- shared/taskboard-automation.mjs:101
  - 舊：`"跳过带 ssh-import 标签的议题：它们是历史 SSH 会话的导入记录，不是新工作，认领会重复启动旧会话。所有 todo 都带该标签时本轮直接结束，不改状态、不暂停自动化。`
  - 新：`"跳過帶 ssh-import 標籤的議題：它們是歷史 SSH 會話的匯入記錄，不是新工作，認領會重複啟動舊會話。所有 todo 都帶該標籤時本輪直接結束，不改狀態、不暫停自動化。`
- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:116
  - 舊：`"新建远程任务成功后，使用 ownedVersion 和显式 --if-version 再次移动到 in_progress；必须用完整 binding 参数保存 create_th`
  - 新：`"新建遠端任務成功後，使用 ownedVersion 和顯式 --if-version 再次移動到 in_progress；必須用完整 binding 引數儲存 create_th`
- …另 5 處同條目

### 46. `项` → `項`（11 次）

- server/jira-config.mjs:68
  - 舊：`throw new JiraConfigError("INVALID_JIRA_PROJECTS", "Jira 项目必须是最多 20 项的数组");`
  - 新：`throw new JiraConfigError("INVALID_JIRA_PROJECTS", "Jira 專案必須是最多 20 項的陣列");`
- server/project-summary.mjs:8
  - 舊：`backlog: "积压事项",`
  - 新：`backlog: "積壓事項",`
- shared/taskboard-automation.mjs:110
  - 舊：``未绑定议题必须先从上述精确远程项目映射解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
  - 新：``未繫結議題必須先從上述精確遠端專案對映解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
- shared/taskboard-automation.mjs:110
  - 舊：``未绑定议题必须先从上述精确远程项目映射解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
  - 新：``未繫結議題必須先從上述精確遠端專案對映解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
- shared/taskboard-automation.mjs:110
  - 舊：``未绑定议题必须先从上述精确远程项目映射解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
  - 新：``未繫結議題必須先從上述精確遠端專案對映解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `
- …另 5 處同條目

### 47. `动认领` → `動認領`（10 次）

- shared/taskboard-automation.mjs:92
  - 舊：`return `Taskboard 自动认领 · ${request.taskboardProjectId}`;`
  - 新：`return `Taskboard 自動認領 · ${request.taskboardProjectId}`;`
- web/src/components/ProjectAutomationMenu.tsx:165
  - 舊：`aria-label={text("自动认领待办设置", "Auto-claim settings")}`
  - 新：`aria-label={text("自動認領待辦設定", "Auto-claim settings")}`
- web/src/components/ProjectAutomationMenu.tsx:169
  - 舊：`<strong>{text("自动认领待办", "Auto-claim tasks")}</strong>`
  - 新：`<strong>{text("自動認領待辦", "Auto-claim tasks")}</strong>`
- web/src/components/ProjectAutomationMenu.tsx:215
  - 舊：`: text("额度已用尽，自动认领已暂停", "Quota is exhausted. Auto-claim is paused.")`
  - 新：`: text("額度已用盡，自動認領已暫停", "Quota is exhausted. Auto-claim is paused.")`
- web/src/components/ProjectAutomationMenu.tsx:226
  - 舊：`"额度状态未知，自动认领已暂停",`
  - 新：`"額度狀態未知，自動認領已暫停",`
- web/src/components/ProjectAutomationMenu.tsx:309
  - 舊：`"当前待办任务都需要等待，已暂停本轮自动认领。新增可执行任务，或更新任务说明、最新评论后，将自动重新判断。",`
  - 新：`"當前待辦任務都需要等待，已暫停本輪自動認領。新增可執行任務，或更新任務說明、最新評論後，將自動重新判斷。",`
- …另 4 處同條目

### 48. `会话` → `會話`（9 次）

- shared/taskboard-automation.mjs:101
  - 舊：`"跳过带 ssh-import 标签的议题：它们是历史 SSH 会话的导入记录，不是新工作，认领会重复启动旧会话。所有 todo 都带该标签时本轮直接结束，不改状态、不暂停自动化。`
  - 新：`"跳過帶 ssh-import 標籤的議題：它們是歷史 SSH 會話的匯入記錄，不是新工作，認領會重複啟動舊會話。所有 todo 都帶該標籤時本輪直接結束，不改狀態、不暫停自動化。`
- shared/taskboard-automation.mjs:107
  - 舊：``本自动化仅在本机作为任务面板控制器运行；实际开发必须派发到 Codex SSH 远程项目。导入项目的基础 identity 是 projectId=${JSON.stringif`
  - 新：``本自動化僅在本機作為任務面板控制器執行；實際開發必須派發到 Codex SSH 遠端專案。匯入專案的基礎 identity 是 projectId=${JSON.stringif`
- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:121
  - 舊：``确认允许开始后，只有 threadId 和 threadBinding 都为空且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前认领。认领必须使用刚读取的 ve`
  - 新：``確認允許開始後，只有 threadId 和 threadBinding 都為空且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前認領。認領必須使用剛讀取的 v`
- shared/taskboard-automation.mjs:122
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、未绑定其他会话、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、未繫結其他會話、未歸檔且描述和最新評論未變化時，用最`
- …另 3 處同條目

### 49. `复` → `複`（9 次）

- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:116
  - 舊：`"新建远程任务成功后，使用 ownedVersion 和显式 --if-version 再次移动到 in_progress；必须用完整 binding 参数保存 create_th`
  - 新：`"新建遠端任務成功後，使用 ownedVersion 和顯式 --if-version 再次移動到 in_progress；必須用完整 binding 引數儲存 create_th`
- web/src/components/TaskDetail.tsx:236
  - 舊：`recurrence: ["重复", "recurrence"],`
  - 新：`recurrence: ["重複", "recurrence"],`
- web/src/components/TaskDetail.tsx:1881
  - 舊：`<span className="detail-property-label">{text("重复", "Recurrence")}</span>`
  - 新：`<span className="detail-property-label">{text("重複", "Recurrence")}</span>`
- web/src/components/TaskDetail.tsx:1885
  - 舊：`{ value: "", label: text("不重复", "Does not repeat"), icon: <RecurrenceIcon color="currentCo`
  - 新：`{ value: "", label: text("不重複", "Does not repeat"), icon: <RecurrenceIcon color="currentCo`
- web/src/components/TaskDetail.tsx:1895
  - 舊：`ariaLabel={text("重复", "Recurrence")}`
  - 新：`ariaLabel={text("重複", "Recurrence")}`
- …另 3 處同條目

### 50. `并` → `並`（9 次）

- shared/taskboard-automation.mjs:100
  - 舊：`"从返回的 todo 中只选择依赖已完成的议题：relations.blockedBy 为空，或其中每个依赖的 status 都严格等于 done。无依赖的 todo 仍可并行处理`
  - 新：`"從返回的 todo 中只選擇依賴已完成的議題：relations.blockedBy 為空，或其中每個依賴的 status 都嚴格等於 done。無依賴的 todo 仍可並行處理`
- shared/taskboard-automation.mjs:102
  - 舊：`"每次仅处理一个符合依赖条件的 todo：选定后先用 issue get 读取最新议题内容，并用 comment list 读取全部评论。根据描述和最新评论判断是否允许开始；若其中`
  - 新：`"每次僅處理一個符合依賴條件的 todo：選定後先用 issue get 讀取最新議題內容，並用 comment list 讀取全部評論。根據描述和最新評論判斷是否允許開始；若其中`
- shared/taskboard-automation.mjs:110
  - 舊：``未绑定议题必须先从上述精确远程项目映射解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
  - 新：``未繫結議題必須先從上述精確遠端專案對映解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
- shared/taskboard-automation.mjs:110
  - 舊：``未绑定议题必须先从上述精确远程项目映射解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
  - 新：``未繫結議題必須先從上述精確遠端專案對映解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
- shared/taskboard-automation.mjs:114
  - 舊：`"确认旧会话 stale 后，必须先用 comment add 保存一条历史记录，并同时传 --thread-id、--binding-thread-id、--binding-co`
  - 新：`"確認舊會話 stale 後，必須先用 comment add 儲存一條歷史記錄，並同時傳 --thread-id、--binding-thread-id、--binding-co`
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `
- …另 3 處同條目

### 51. `径` → `徑`（9 次）

- shared/taskboard-automation.mjs:110
  - 舊：``未绑定议题必须先从上述精确远程项目映射解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
  - 新：``未繫結議題必須先從上述精確遠端專案對映解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:114
  - 舊：`"确认旧会话 stale 后，必须先用 comment add 保存一条历史记录，并同时传 --thread-id、--binding-thread-id、--binding-co`
  - 新：`"確認舊會話 stale 後，必須先用 comment add 儲存一條歷史記錄，並同時傳 --thread-id、--binding-thread-id、--binding-co`
- web/src/App.tsx:1057
  - 舊：`"任务面板还没有读取到 Skill 路径",`
  - 新：`"任務面板還沒有讀取到 Skill 路徑",`
- web/src/App.tsx:1097
  - 舊：`"任务面板还没有读取到 Skill 路径",`
  - 新：`"任務面板還沒有讀取到 Skill 路徑",`
- web/src/components/AiChat.tsx:909
  - 舊：`if (typeof event.data?.path === "string" && event.data.path.trim()) return text("查看路径", "V`
  - 新：`if (typeof event.data?.path === "string" && event.data.path.trim()) return text("檢視路徑", "V`
- …另 3 處同條目

### 52. `筛选` → `篩選`（9 次）

- web/src/App.tsx:3891
  - 舊：`? text("当前筛选下无匹配议题", "No issues match the current filters")`
  - 新：`? text("當前篩選下無匹配議題", "No issues match the current filters")`
- web/src/components/IssueListView.tsx:174
  - 舊：`? text("当前筛选下没有匹配议题", "No issues match the current filters")`
  - 新：`? text("當前篩選下沒有匹配議題", "No issues match the current filters")`
- web/src/components/OtherTasksPanel.tsx:123
  - 舊：`? text("当前筛选下无匹配议题", "No issues match the current filters")`
  - 新：`? text("當前篩選下無匹配議題", "No issues match the current filters")`
- web/src/components/OtherTasksPanel.tsx:338
  - 舊：`? text("当前筛选下无匹配议题", "No issues match the current filters")`
  - 新：`? text("當前篩選下無匹配議題", "No issues match the current filters")`
- web/src/components/TaskFilterMenu.tsx:449
  - 舊：`<span className="sr-only">{text("筛选值", "Filter values")}</span>`
  - 新：`<span className="sr-only">{text("篩選值", "Filter values")}</span>`
- web/src/components/TaskFilterMenu.tsx:454
  - 舊：`placeholder={text("筛选…", "Filter…")}`
  - 新：`placeholder={text("篩選…", "Filter…")}`
- …另 3 處同條目

### 53. `额` → `額`（9 次）

- web/src/components/ProjectAutomationMenu.tsx:97
  - 舊：`? text("额度暂停", "Paused by quota")`
  - 新：`? text("額度暫停", "Paused by quota")`
- web/src/components/ProjectAutomationMenu.tsx:99
  - 舊：`? text("额度不可用", "Quota unavailable")`
  - 新：`? text("額度不可用", "Quota unavailable")`
- web/src/components/ProjectAutomationMenu.tsx:101
  - 舊：`? text("额度未知", "Quota unknown")`
  - 新：`? text("額度未知", "Quota unknown")`
- web/src/components/ProjectAutomationMenu.tsx:208
  - 舊：`{quota?.state === "available" && text("当前额度可用", "Quota is available")}`
  - 新：`{quota?.state === "available" && text("當前額度可用", "Quota is available")}`
- web/src/components/ProjectAutomationMenu.tsx:212
  - 舊：``额度已用尽，预计 ${formatResetTime(quota.resetsAt, locale)} 恢复`,`
  - 新：``額度已用盡，預計 ${formatResetTime(quota.resetsAt, locale)} 恢復`,`
- web/src/components/ProjectAutomationMenu.tsx:215
  - 舊：`: text("额度已用尽，自动认领已暂停", "Quota is exhausted. Auto-claim is paused.")`
  - 新：`: text("額度已用盡，自動認領已暫停", "Quota is exhausted. Auto-claim is paused.")`
- …另 3 處同條目

### 54. `于` → `於`（8 次）

- shared/taskboard-automation.mjs:100
  - 舊：`"从返回的 todo 中只选择依赖已完成的议题：relations.blockedBy 为空，或其中每个依赖的 status 都严格等于 done。无依赖的 todo 仍可并行处理`
  - 新：`"從返回的 todo 中只選擇依賴已完成的議題：relations.blockedBy 為空，或其中每個依賴的 status 都嚴格等於 done。無依賴的 todo 仍可並行處理`
- shared/taskboard-automation.mjs:103
  - 舊：`"完成 issue get 和 comment list 后、移动状态前，必须再次运行 issue get，并复核 relations.blockedBy 仍为空或其中每个依赖的 `
  - 新：`"完成 issue get 和 comment list 後、移動狀態前，必須再次執行 issue get，並複核 relations.blockedBy 仍為空或其中每個依賴的 `
- shared/taskboard-automation.mjs:110
  - 舊：``未绑定议题必须先从上述精确远程项目映射解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
  - 新：``未繫結議題必須先從上述精確遠端專案對映解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
- shared/taskboard-automation.mjs:116
  - 舊：`"新建远程任务成功后，使用 ownedVersion 和显式 --if-version 再次移动到 in_progress；必须用完整 binding 参数保存 create_th`
  - 新：`"新建遠端任務成功後，使用 ownedVersion 和顯式 --if-version 再次移動到 in_progress；必須用完整 binding 引數儲存 create_th`
- web/src/components/IssueRelations.tsx:431
  - 舊：`{ type: "blocked_by", field: "blockedBy", chineseLabel: "阻塞于", englishLabel: "Blocked by",`
  - 新：`{ type: "blocked_by", field: "blockedBy", chineseLabel: "阻塞於", englishLabel: "Blocked by",`
- web/src/components/OtherTasksPanel.tsx:342
  - 舊：`? text("搜索和筛选会同步作用于所有状态。", "Search and filters apply to every status.")`
  - 新：`? text("搜尋和篩選會同步作用於所有狀態。", "Search and filters apply to every status.")`
- …另 2 處同條目

### 55. `强` → `強`（8 次）

- web/src/components/AiChat.tsx:3234
  - 舊：`aria-label={text("模型与推理强度", "Model and reasoning effort")}`
  - 新：`aria-label={text("模型與推理強度", "Model and reasoning effort")}`
- web/src/components/AiChat.tsx:3242
  - 舊：`<span>{text("推理强度", "Reasoning effort")}</span>`
  - 新：`<span>{text("推理強度", "Reasoning effort")}</span>`
- web/src/components/AiChat.tsx:3259
  - 舊：`aria-label={text("返回模型与推理强度", "Back to model and reasoning effort")}`
  - 新：`aria-label={text("返回模型與推理強度", "Back to model and reasoning effort")}`
- web/src/components/AiChat.tsx:3286
  - 舊：`aria-label={text("选择推理强度", "Select reasoning effort")}`
  - 新：`aria-label={text("選擇推理強度", "Select reasoning effort")}`
- web/src/components/AiChat.tsx:3291
  - 舊：`aria-label={text("返回模型与推理强度", "Back to model and reasoning effort")}`
  - 新：`aria-label={text("返回模型與推理強度", "Back to model and reasoning effort")}`
- web/src/components/AiChat.tsx:3296
  - 舊：`<strong>{text("推理强度", "Reasoning effort")}</strong>`
  - 新：`<strong>{text("推理強度", "Reasoning effort")}</strong>`
- …另 2 處同條目

### 56. `确` → `確`（8 次）

- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:116
  - 舊：`"新建远程任务成功后，使用 ownedVersion 和显式 --if-version 再次移动到 in_progress；必须用完整 binding 参数保存 create_th`
  - 新：`"新建遠端任務成功後，使用 ownedVersion 和顯式 --if-version 再次移動到 in_progress；必須用完整 binding 引數儲存 create_th`
- shared/taskboard-automation.mjs:116
  - 舊：`"新建远程任务成功后，使用 ownedVersion 和显式 --if-version 再次移动到 in_progress；必须用完整 binding 参数保存 create_th`
  - 新：`"新建遠端任務成功後，使用 ownedVersion 和顯式 --if-version 再次移動到 in_progress；必須用完整 binding 引數儲存 create_th`
- shared/taskboard-automation.mjs:117
  - 舊：`"使用 Codex wait_threads 等待远程会话时，目标必须使用任务保存的 threadBinding.threadId 和 threadBinding.codexHos`
  - 新：`"使用 Codex wait_threads 等待遠端會話時，目標必須使用任務儲存的 threadBinding.threadId 和 threadBinding.codexHos`
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `
- …另 2 處同條目

### 57. `补` → `補`（8 次）

- web/src/components/AiChat.tsx:2370
  - 舊：`"补全来源无效，请重新打开任务草稿",`
  - 新：`"補全來源無效，請重新開啟任務草稿",`
- web/src/components/AiChat.tsx:2385
  - 舊：`"补全来源已失效，请重新选择 Skill",`
  - 新：`"補全來源已失效，請重新選擇 Skill",`
- web/src/components/AiChat.tsx:3062
  - 舊：`aria-label={text("Composer 补全", "Composer completions")}`
  - 新：`aria-label={text("Composer 補全", "Composer completions")}`
- web/src/components/AiChat.tsx:3068
  - 舊：`{text("正在读取补全…", "Loading completions…")}`
  - 新：`{text("正在讀取補全…", "Loading completions…")}`
- web/src/components/AiChat.tsx:3074
  - 舊：`? text("补全来源暂时不可用", "Completion sources are temporarily unavailable.")`
  - 新：`? text("補全來源暫時不可用", "Completion sources are temporarily unavailable.")`
- web/src/components/ComposerCompletionMenu.tsx:121
  - 舊：`aria-label={text("Composer 补全", "Composer completions")}`
  - 新：`aria-label={text("Composer 補全", "Composer completions")}`
- …另 2 處同條目

### 58. `调用` → `呼叫`（8 次）

- server/project-summary.mjs:42
  - 舊：`"要求：只输出一段 60 至 120 字的简体中文；直接说明当前进展、主要风险或阻碍、下一步重点；不要使用标题、列表或 Markdown；不要调用工具。",`
  - 新：`"要求：只輸出一段 60 至 120 字的簡體中文；直接說明當前進展、主要風險或阻礙、下一步重點；不要使用標題、列表或 Markdown；不要呼叫工具。",`
- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `
- web/src/components/AiChat.tsx:807
  - 舊：`mcp: ["调用 MCP", "Use MCP"],`
  - 新：`mcp: ["呼叫 MCP", "Use MCP"],`
- …另 2 處同條目

### 59. `连接` → `連線`（8 次）

- server/jira-integration.mjs:184
  - 舊：`timedOut ? "连接 Jira 超时" : "无法连接 Jira，请检查地址和内网连接",`
  - 新：`timedOut ? "連線 Jira 超時" : "無法連線 Jira，請檢查地址和內網連線",`
- server/jira-integration.mjs:184
  - 舊：`timedOut ? "连接 Jira 超时" : "无法连接 Jira，请检查地址和内网连接",`
  - 新：`timedOut ? "連線 Jira 超時" : "無法連線 Jira，請檢查地址和內網連線",`
- server/jira-integration.mjs:450
  - 舊：`"此任务不属于当前 Jira 连接，请重新同步后再操作",`
  - 新：`"此任務不屬於當前 Jira 連線，請重新同步後再操作",`
- server/jira-integration.mjs:502
  - 舊：`"此任务不属于当前 Jira 连接，请重新同步后再操作",`
  - 新：`"此任務不屬於當前 Jira 連線，請重新同步後再操作",`
- web/src/App.tsx:3520
  - 舊：`: text("连接 Jira", "Connect Jira")}`
  - 新：`: text("連線 Jira", "Connect Jira")}`
- web/src/api.ts:131
  - 舊：`"暂时无法连接 Taskboard 服务，请稍后重试。",`
  - 新：`"暫時無法連線 Taskboard 服務，請稍後重試。",`
- …另 2 處同條目

### 60. `传` → `傳`（7 次）

- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`
- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:117
  - 舊：`"使用 Codex wait_threads 等待远程会话时，目标必须使用任务保存的 threadBinding.threadId 和 threadBinding.codexHos`
  - 新：`"使用 Codex wait_threads 等待遠端會話時，目標必須使用任務儲存的 threadBinding.threadId 和 threadBinding.codexHos`
- shared/taskboard-automation.mjs:121
  - 舊：``确认允许开始后，只有 threadId 和 threadBinding 都为空且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前认领。认领必须使用刚读取的 ve`
  - 新：``確認允許開始後，只有 threadId 和 threadBinding 都為空且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前認領。認領必須使用剛讀取的 v`
- shared/taskboard-automation.mjs:121
  - 舊：``确认允许开始后，只有 threadId 和 threadBinding 都为空且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前认领。认领必须使用刚读取的 ve`
  - 新：``確認允許開始後，只有 threadId 和 threadBinding 都為空且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前認領。認領必須使用剛讀取的 v`
- web/src/components/InlineMediaComposer.tsx:1398
  - 舊：``“${oversized.name}” 超过 25 MB，无法上传。`,`
  - 新：``“${oversized.name}” 超過 25 MB，無法上傳。`,`
- …另 1 處同條目

### 61. `图` → `圖`（7 次）

- web/src/App.tsx:3611
  - 舊：`{text("甘特图", "Gantt")}`
  - 新：`{text("甘特圖", "Gantt")}`
- web/src/App.tsx:3836
  - 舊：`<Suspense fallback={<div className="board-view-loading">{text("正在打开甘特图…", "Opening Gantt…"`
  - 新：`<Suspense fallback={<div className="board-view-loading">{text("正在開啟甘特圖…", "Opening Gantt…"`
- web/src/components/DashboardView.tsx:953
  - 舊：`<div className="dashboard-contribution-legend" aria-label={text("贡献强度图例", "Contribution in`
  - 新：`<div className="dashboard-contribution-legend" aria-label={text("貢獻強度圖例", "Contribution in`
- web/src/components/InlineMediaComposer.tsx:199
  - 舊：`aria-label={text(`移除 ${segment.alt || "图片"}`, `Remove ${segment.alt || "image"}`)}`
  - 新：`aria-label={text(`移除 ${segment.alt || "圖片"}`, `Remove ${segment.alt || "image"}`)}`
- web/src/components/MarkdownDocument.tsx:386
  - 舊：`"无法渲染 Mermaid 图，下面显示图表源码。",`
  - 新：`"無法渲染 Mermaid 圖，下面顯示圖表原始碼。",`
- web/src/components/MarkdownDocument.tsx:386
  - 舊：`"无法渲染 Mermaid 图，下面显示图表源码。",`
  - 新：`"無法渲染 Mermaid 圖，下面顯示圖表原始碼。",`
- …另 1 處同條目

### 62. `地` → `機使`（7 次）

- server/app.mjs:411
  - 舊：`return { type: "user", id: "local-user", name: "本地用户", avatarUrl: null };`
  - 新：`return { type: "user", id: "local-user", name: "本機使用者", avatarUrl: null };`
- server/database.mjs:298
  - 舊：`creator_name TEXT NOT NULL DEFAULT '本地用户',`
  - 新：`creator_name TEXT NOT NULL DEFAULT '本機使用者',`
- server/database.mjs:302
  - 舊：`assignee_name TEXT NOT NULL DEFAULT '本地用户',`
  - 新：`assignee_name TEXT NOT NULL DEFAULT '本機使用者',`
- server/database.mjs:548
  - 舊：`this.database.exec("ALTER TABLE tasks ADD COLUMN creator_name TEXT NOT NULL DEFAULT '本地用户'`
  - 新：`this.database.exec("ALTER TABLE tasks ADD COLUMN creator_name TEXT NOT NULL DEFAULT '本機使用者`
- web/src/App.tsx:300
  - 舊：`name: "本地用户",`
  - 新：`name: "本機使用者",`
- web/src/App.tsx:1021
  - 舊：`name: text("本地用户", "Local user"),`
  - 新：`name: text("本機使用者", "Local user"),`
- …另 1 處同條目

### 63. `将` → `將`（7 次）

- server/jira-integration.mjs:343
  - 舊：``Jira 当前工作流不能将 ${issueKey} 移到目标状态`,`
  - 新：``Jira 當前工作流不能將 ${issueKey} 移到目標狀態`,`
- server/jira-integration.mjs:351
  - 舊：``Jira 有多个工作流操作可将 ${issueKey} 移到目标状态，请在 Jira 中选择`,`
  - 新：``Jira 有多個工作流操作可將 ${issueKey} 移到目標狀態，請在 Jira 中選擇`,`
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `
- web/src/App.tsx:4150
  - 舊：``“${pendingArchivedTaskDelete.title}”及其评论和附件将被永久删除，此操作无法撤销。`,`
  - 新：``“${pendingArchivedTaskDelete.title}”及其評論和附件將被永久刪除，此操作無法撤銷。`,`
- web/src/components/DashboardView.tsx:965
  - 舊：`<header><span>{text("即将到期", "Due soon")}</span></header>`
  - 新：`<header><span>{text("即將到期", "Due soon")}</span></header>`
- web/src/components/ProjectAutomationMenu.tsx:309
  - 舊：`"当前待办任务都需要等待，已暂停本轮自动认领。新增可执行任务，或更新任务说明、最新评论后，将自动重新判断。",`
  - 新：`"當前待辦任務都需要等待，已暫停本輪自動認領。新增可執行任務，或更新任務說明、最新評論後，將自動重新判斷。",`
- …另 1 處同條目

### 64. `碍` → `礙`（7 次）

- server/project-summary.mjs:12
  - 舊：`blocked: "遇到阻碍",`
  - 新：`blocked: "遇到阻礙",`
- server/project-summary.mjs:42
  - 舊：`"要求：只输出一段 60 至 120 字的简体中文；直接说明当前进展、主要风险或阻碍、下一步重点；不要使用标题、列表或 Markdown；不要调用工具。",`
  - 新：`"要求：只輸出一段 60 至 120 字的簡體中文；直接說明當前進展、主要風險或阻礙、下一步重點；不要使用標題、列表或 Markdown；不要呼叫工具。",`
- web/src/components/BoardCardDisplayMenu.tsx:325
  - 舊：`? text("遇到阻碍（默认隐藏）", "Blocked (hidden by default)")`
  - 新：`? text("遇到阻礙（預設隱藏）", "Blocked (hidden by default)")`
- web/src/components/BoardColumn.tsx:17
  - 舊：`blocked: { label: "遇到阻碍", tone: "blocked" },`
  - 新：`blocked: { label: "遇到阻礙", tone: "blocked" },`
- web/src/components/DashboardView.tsx:723
  - 舊：``所有项目共有 ${tasks.length} 个议题，${completedTasks.length} 个已完成，${activeTasks.length} 个尚未结束；当前 $`
  - 新：``所有專案共有 ${tasks.length} 個議題，${completedTasks.length} 個已完成，${activeTasks.length} 個尚未結束；當前 $`
- web/src/components/GanttView.tsx:49
  - 舊：`{ id: "blocked", chineseLabel: "遇到阻碍", englishLabel: "Blocked", statuses: ["blocked"], def`
  - 新：`{ id: "blocked", chineseLabel: "遇到阻礙", englishLabel: "Blocked", statuses: ["blocked"], def`
- …另 1 處同條目

### 65. `该议题` → `該議題`（7 次）

- web/src/App.tsx:2650
  - 舊：`"该议题已在其他位置更新，看板已重新同步。",`
  - 新：`"該議題已在其他位置更新，看板已重新同步。",`
- web/src/App.tsx:2725
  - 舊：`"该议题已在其他位置更新，看板已重新同步。",`
  - 新：`"該議題已在其他位置更新，看板已重新同步。",`
- web/src/App.tsx:2783
  - 舊：`"该议题已在其他位置更新，看板已重新同步。",`
  - 新：`"該議題已在其他位置更新，看板已重新同步。",`
- web/src/App.tsx:2835
  - 舊：`"该议题已在其他位置更新，看板已重新同步。",`
  - 新：`"該議題已在其他位置更新，看板已重新同步。",`
- web/src/App.tsx:2860
  - 舊：`"该议题已在其他位置更新，看板已重新同步。",`
  - 新：`"該議題已在其他位置更新，看板已重新同步。",`
- web/src/App.tsx:2886
  - 舊：`"该议题已在其他位置更新，看板已重新同步。",`
  - 新：`"該議題已在其他位置更新，看板已重新同步。",`
- …另 1 處同條目

### 66. `负责` → `負責`（7 次）

- web/src/components/IssueListView.tsx:150
  - 舊：`aria-label={text(`${displayIdentifier} 负责人`, `${displayIdentifier} assignee`)}`
  - 新：`aria-label={text(`${displayIdentifier} 負責人`, `${displayIdentifier} assignee`)}`
- web/src/components/TaskCard.tsx:391
  - 舊：`ariaLabel={text(`${displayIdentifier} 负责人`, `${displayIdentifier} assignee`)}`
  - 新：`ariaLabel={text(`${displayIdentifier} 負責人`, `${displayIdentifier} assignee`)}`
- web/src/components/TaskCard.tsx:392
  - 舊：`title={text(`负责人：${assignee.name}`, `Assignee: ${assignee.name}`)}`
  - 新：`title={text(`負責人：${assignee.name}`, `Assignee: ${assignee.name}`)}`
- web/src/components/TaskDetail.tsx:232
  - 舊：`assignee: ["负责人", "assignee"],`
  - 新：`assignee: ["負責人", "assignee"],`
- web/src/components/TaskDetail.tsx:1771
  - 舊：`<span className="detail-property-label">{text("负责人", "Assignee")}</span>`
  - 新：`<span className="detail-property-label">{text("負責人", "Assignee")}</span>`
- web/src/components/TaskDetail.tsx:1785
  - 舊：`ariaLabel={text("负责人", "Assignee")}`
  - 新：`ariaLabel={text("負責人", "Assignee")}`
- …另 1 處同條目

### 67. `远程项目` → `遠端專案`（7 次）

- shared/taskboard-automation.mjs:107
  - 舊：``本自动化仅在本机作为任务面板控制器运行；实际开发必须派发到 Codex SSH 远程项目。导入项目的基础 identity 是 projectId=${JSON.stringif`
  - 新：``本自動化僅在本機作為任務面板控制器執行；實際開發必須派發到 Codex SSH 遠端專案。匯入專案的基礎 identity 是 projectId=${JSON.stringif`
- web/src/App.tsx:1051
  - 舊：`"已保存的 SSH 远程项目或主机当前不可用",`
  - 新：`"已儲存的 SSH 遠端專案或主機當前不可用",`
- web/src/App.tsx:2948
  - 舊：`"该对话绑定的 SSH 远程项目或主机当前不可用。",`
  - 新：`"該對話繫結的 SSH 遠端專案或主機當前不可用。",`
- web/src/App.tsx:3054
  - 舊：`"已保存的 SSH 远程项目或主机当前不可用。",`
  - 新：`"已儲存的 SSH 遠端專案或主機當前不可用。",`
- web/src/App.tsx:3068
  - 舊：`"已保存的 SSH 远程项目或主机当前不可用。",`
  - 新：`"已儲存的 SSH 遠端專案或主機當前不可用。",`
- web/src/App.tsx:3123
  - 舊：`"SSH 远程项目缺少精确工作目录映射。",`
  - 新：`"SSH 遠端專案缺少精確工作目錄對映。",`
- …另 1 處同條目

### 68. `选择` → `選擇`（7 次）

- server/jira-integration.mjs:351
  - 舊：``Jira 有多个工作流操作可将 ${issueKey} 移到目标状态，请在 Jira 中选择`,`
  - 新：``Jira 有多個工作流操作可將 ${issueKey} 移到目標狀態，請在 Jira 中選擇`,`
- shared/taskboard-automation.mjs:100
  - 舊：`"从返回的 todo 中只选择依赖已完成的议题：relations.blockedBy 为空，或其中每个依赖的 status 都严格等于 done。无依赖的 todo 仍可并行处理`
  - 新：`"從返回的 todo 中只選擇依賴已完成的議題：relations.blockedBy 為空，或其中每個依賴的 status 都嚴格等於 done。無依賴的 todo 仍可並行處理`
- web/src/components/AiChat.tsx:2385
  - 舊：`"补全来源已失效，请重新选择 Skill",`
  - 新：`"補全來源已失效，請重新選擇 Skill",`
- web/src/components/AiChat.tsx:3254
  - 舊：`aria-label={text("选择模型", "Select model")}`
  - 新：`aria-label={text("選擇模型", "Select model")}`
- web/src/components/AiChat.tsx:3286
  - 舊：`aria-label={text("选择推理强度", "Select reasoning effort")}`
  - 新：`aria-label={text("選擇推理強度", "Select reasoning effort")}`
- web/src/components/LabelPicker.tsx:120
  - 舊：`aria-label={text("选择或创建标签", "Select or create labels")}`
  - 新：`aria-label={text("選擇或建立標籤", "Select or create labels")}`
- …另 1 處同條目

### 69. `与` → `與`（6 次）

- shared/taskboard-automation.mjs:110
  - 舊：``未绑定议题必须先从上述精确远程项目映射解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
  - 新：``未繫結議題必須先從上述精確遠端專案對映解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
- shared/taskboard-automation.mjs:116
  - 舊：`"新建远程任务成功后，使用 ownedVersion 和显式 --if-version 再次移动到 in_progress；必须用完整 binding 参数保存 create_th`
  - 新：`"新建遠端任務成功後，使用 ownedVersion 和顯式 --if-version 再次移動到 in_progress；必須用完整 binding 引數儲存 create_th`
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `
- web/src/components/AiChat.tsx:3234
  - 舊：`aria-label={text("模型与推理强度", "Model and reasoning effort")}`
  - 新：`aria-label={text("模型與推理強度", "Model and reasoning effort")}`
- web/src/components/AiChat.tsx:3259
  - 舊：`aria-label={text("返回模型与推理强度", "Back to model and reasoning effort")}`
  - 新：`aria-label={text("返回模型與推理強度", "Back to model and reasoning effort")}`
- web/src/components/AiChat.tsx:3291
  - 舊：`aria-label={text("返回模型与推理强度", "Back to model and reasoning effort")}`
  - 新：`aria-label={text("返回模型與推理強度", "Back to model and reasoning effort")}`

### 70. `关闭` → `關閉`（6 次）

- integrations/deepseek-harness/client.js:103
  - 舊：`"关闭",`
  - 新：`"關閉",`
- web/src/App.tsx:1890
  - 舊：`"Taskboard 消息桥已关闭",`
  - 新：`"Taskboard 訊息橋已關閉",`
- web/src/App.tsx:3700
  - 舊：`? text("关闭其他任务", "Close other issues")`
  - 新：`? text("關閉其他任務", "Close other issues")`
- web/src/components/AiChat.tsx:2816
  - 舊：`aria-label={text("关闭 AI 对话", "Close AI chat")}`
  - 新：`aria-label={text("關閉 AI 對話", "Close AI chat")}`
- web/src/components/AiChat.tsx:2817
  - 舊：`title={text("关闭", "Close")}`
  - 新：`title={text("關閉", "Close")}`
- web/src/components/ProjectAutomationMenu.tsx:191
  - 舊：`<span>{text("根据额度启用/关闭", "Use quota limits")}</span>`
  - 新：`<span>{text("根據額度啟用/關閉", "Use quota limits")}</span>`

### 71. `发` → `傳`（6 次）

- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `
- web/src/components/AiChat.tsx:2990
  - 舊：`aria-label={text("发送给 Codex 的消息", "Message to Codex")}`
  - 新：`aria-label={text("傳送給 Codex 的訊息", "Message to Codex")}`
- web/src/components/AiChat.tsx:3328
  - 舊：`aria-label={text("发送消息", "Send message")}`
  - 新：`aria-label={text("傳送訊息", "Send message")}`
- web/src/components/AiChat.tsx:3329
  - 舊：`title={text("发送", "Send")}`
  - 新：`title={text("傳送", "Send")}`
- web/src/components/AiChat.tsx:3349
  - 舊：`"本次消息允许 Codex 访问工作区之外的文件和命令。确认只对本次发送生效。",`
  - 新：`"本次訊息允許 Codex 訪問工作區之外的檔案和命令。確認只對本次傳送生效。",`

### 72. `字段` → `欄位`（6 次）

- server/jira-config.mjs:107
  - 舊：`throw new JiraConfigError("INVALID_JIRA_CONFIG", "Jira 配置文件包含未知字段");`
  - 新：`throw new JiraConfigError("INVALID_JIRA_CONFIG", "Jira 配置檔案包含未知欄位");`
- server/jira-integration.mjs:472
  - 舊：`"请分开修改 Jira 状态和其他字段",`
  - 新：`"請分開修改 Jira 狀態和其他欄位",`
- shared/taskboard-automation.mjs:116
  - 舊：`"新建远程任务成功后，使用 ownedVersion 和显式 --if-version 再次移动到 in_progress；必须用完整 binding 参数保存 create_th`
  - 新：`"新建遠端任務成功後，使用 ownedVersion 和顯式 --if-version 再次移動到 in_progress；必須用完整 binding 引數儲存 create_th`
- shared/taskboard-automation.mjs:121
  - 舊：``确认允许开始后，只有 threadId 和 threadBinding 都为空且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前认领。认领必须使用刚读取的 ve`
  - 新：``確認允許開始後，只有 threadId 和 threadBinding 都為空且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前認領。認領必須使用剛讀取的 v`
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `

### 73. `将议题` → `將議題`（6 次）

- shared/taskboard-automation.mjs:109
  - 舊：`"先检查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
  - 新：`"先檢查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
- shared/taskboard-automation.mjs:116
  - 舊：`"新建远程任务成功后，使用 ownedVersion 和显式 --if-version 再次移动到 in_progress；必须用完整 binding 参数保存 create_th`
  - 新：`"新建遠端任務成功後，使用 ownedVersion 和顯式 --if-version 再次移動到 in_progress；必須用完整 binding 引數儲存 create_th`
- shared/taskboard-automation.mjs:117
  - 舊：`"使用 Codex wait_threads 等待远程会话时，目标必须使用任务保存的 threadBinding.threadId 和 threadBinding.codexHos`
  - 新：`"使用 Codex wait_threads 等待遠端會話時，目標必須使用任務儲存的 threadBinding.threadId 和 threadBinding.codexHos`
- shared/taskboard-automation.mjs:117
  - 舊：`"使用 Codex wait_threads 等待远程会话时，目标必须使用任务保存的 threadBinding.threadId 和 threadBinding.codexHos`
  - 新：`"使用 Codex wait_threads 等待遠端會話時，目標必須使用任務儲存的 threadBinding.threadId 和 threadBinding.codexHos`
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `
- shared/taskboard-automation.mjs:125
  - 舊：`"执行完成并验证后，先用 comment add 记录关键改动、验证结果、执行结果和剩余风险，再使用 ownedVersion、显式 --if-version 和认领时保存的完整 `
  - 新：`"執行完成並驗證後，先用 comment add 記錄關鍵改動、驗證結果、執行結果和剩餘風險，再使用 ownedVersion、顯式 --if-version 和認領時儲存的完整 `

### 74. `文件` → `檔案`（6 次）

- server/jira-config.mjs:107
  - 舊：`throw new JiraConfigError("INVALID_JIRA_CONFIG", "Jira 配置文件包含未知字段");`
  - 新：`throw new JiraConfigError("INVALID_JIRA_CONFIG", "Jira 配置檔案包含未知欄位");`
- web/src/components/AiChat.tsx:255
  - 舊：`"read-only": ["编辑外部文件和使用互联网时始终询问", "Always ask before editing external files or using the `
  - 新：`"read-only": ["編輯外部檔案和使用網際網路時始終詢問", "Always ask before editing external files or using the`
- web/src/components/AiChat.tsx:257
  - 舊：`"danger-full-access": ["不受限制地访问互联网和您电脑上的任何文件", "Access the internet and any file on your c`
  - 新：`"danger-full-access": ["不受限制地訪問網際網路和您電腦上的任何檔案", "Access the internet and any file on your `
- web/src/components/AiChat.tsx:805
  - 舊：`file: ["文件修改", "File changes"],`
  - 新：`file: ["檔案修改", "File changes"],`
- web/src/components/AiChat.tsx:806
  - 舊：`file_change: ["文件修改", "File changes"],`
  - 新：`file_change: ["檔案修改", "File changes"],`
- web/src/components/AiChat.tsx:3349
  - 舊：`"本次消息允许 Codex 访问工作区之外的文件和命令。确认只对本次发送生效。",`
  - 新：`"本次訊息允許 Codex 訪問工作區之外的檔案和命令。確認只對本次傳送生效。",`

### 75. `机` → `機`（6 次）

- shared/taskboard-automation.mjs:107
  - 舊：``本自动化仅在本机作为任务面板控制器运行；实际开发必须派发到 Codex SSH 远程项目。导入项目的基础 identity 是 projectId=${JSON.stringif`
  - 新：``本自動化僅在本機作為任務面板控制器執行；實際開發必須派發到 Codex SSH 遠端專案。匯入專案的基礎 identity 是 projectId=${JSON.stringif`
- shared/taskboard-automation.mjs:109
  - 舊：`"先检查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
  - 新：`"先檢查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
- shared/taskboard-automation.mjs:109
  - 舊：`"先检查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
  - 新：`"先檢查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
- shared/taskboard-automation.mjs:110
  - 舊：``未绑定议题必须先从上述精确远程项目映射解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
  - 新：``未繫結議題必須先從上述精確遠端專案對映解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
- shared/taskboard-automation.mjs:110
  - 舊：``未绑定议题必须先从上述精确远程项目映射解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
  - 新：``未繫結議題必須先從上述精確遠端專案對映解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
- web/src/App.tsx:3064
  - 舊：`"目标 SSH worktree 未在保存的主机中添加或映射。",`
  - 新：`"目標 SSH worktree 未在儲存的主機中新增或對映。",`

### 76. `码` → `碼`（6 次）

- server/jira-config.mjs:59
  - 舊：`"Jira 密码不能为空且不能超过 4096 个字符",`
  - 新：`"Jira 密碼不能為空且不能超過 4096 個字元",`
- server/jira-integration.mjs:193
  - 舊：`"Jira 登录失败，请检查用户名、密码、Basic Auth 或 CAPTCHA 状态",`
  - 新：`"Jira 登入失敗，請檢查使用者名稱、密碼、Basic Auth 或 CAPTCHA 狀態",`
- server/jira-integration.mjs:413
  - 舊：`"修改 Jira 地址或用户名时必须重新输入密码",`
  - 新：`"修改 Jira 地址或使用者名稱時必須重新輸入密碼",`
- server/project-summary.mjs:138
  - 舊：`throw new Error(terminalError || `Codex 退出码 ${result.exitCode}`);`
  - 新：`throw new Error(terminalError || `Codex 退出碼 ${result.exitCode}`);`
- web/src/components/JiraConnectionDialog.tsx:87
  - 舊：`"HTTP 会在内网中以可读取形式传输账号密码。",`
  - 新：`"HTTP 會在內網中以可讀取形式傳輸賬號密碼。",`
- web/src/components/JiraConnectionDialog.tsx:113
  - 舊：`<span>{text("密码 / API token", "Password / API token")}</span>`
  - 新：`<span>{text("密碼 / API token", "Password / API token")}</span>`

### 77. `称` → `稱`（6 次）

- server/jira-config.mjs:79
  - 舊：`"Jira 项目名称或 Key 不能为空、不能包含控制字符，且不能超过 128 个字符",`
  - 新：`"Jira 專案名稱或 Key 不能為空、不能包含控制字元，且不能超過 128 個字元",`
- server/jira-config.mjs:117
  - 舊：`throw new JiraConfigError("INVALID_JIRA_CONFIG", "Jira 配置缺少用户显示名称");`
  - 新：`throw new JiraConfigError("INVALID_JIRA_CONFIG", "Jira 配置缺少使用者顯示名稱");`
- web/src/App.tsx:4024
  - 舊：`<span>{text("项目名称", "Project name")}</span>`
  - 新：`<span>{text("專案名稱", "Project name")}</span>`
- web/src/components/JiraConnectionDialog.tsx:93
  - 舊：`<span>{text("Jira 项目（名称或 Key，可多选）", "Jira projects (name or key, multiple allowed)")}</spa`
  - 新：`<span>{text("Jira 專案（名稱或 Key，可多選）", "Jira projects (name or key, multiple allowed)")}</spa`
- web/src/components/TaskFilterMenu.tsx:209
  - 舊：`{ value: "name", label: text("名称排序", "Name order") },`
  - 新：`{ value: "name", label: text("名稱排序", "Name order") },`
- web/src/components/TaskFilterMenu.tsx:250
  - 舊：`keywords: "sort order name priority 默认 名称 优先级",`
  - 新：`keywords: "sort order name priority 預設 名稱 優先順序",`

### 78. `范围` → `範圍`（6 次）

- server/app.mjs:3004
  - 舊：`throw new ApiError(409, "JIRA_ARCHIVE_UNAVAILABLE", "Jira 任务由同步范围自动管理，不能手动归档");`
  - 新：`throw new ApiError(409, "JIRA_ARCHIVE_UNAVAILABLE", "Jira 任務由同步範圍自動管理，不能手動歸檔");`
- server/app.mjs:3023
  - 舊：`throw new ApiError(409, "JIRA_RESTORE_UNAVAILABLE", "Jira 任务由同步范围自动管理，不能手动恢复");`
  - 新：`throw new ApiError(409, "JIRA_RESTORE_UNAVAILABLE", "Jira 任務由同步範圍自動管理，不能手動恢復");`
- web/src/components/DashboardView.tsx:344
  - 舊：`<span className="tone-scope"><i />{text("范围", "Scope")} <strong>{progressData.scope}</stro`
  - 新：`<span className="tone-scope"><i />{text("範圍", "Scope")} <strong>{progressData.scope}</stro`
- web/src/components/DashboardView.tsx:355
  - 舊：``项目累计进度：范围 ${progressData.scope}，已开始 ${progressData.started}，已完成 ${progressData.completed}`
  - 新：``專案累計進度：範圍 ${progressData.scope}，已開始 ${progressData.started}，已完成 ${progressData.completed}`
- web/src/components/DashboardView.tsx:445
  - 舊：`<text x="12" y="40">{text("范围", "Scope")} {hoveredProgressPoint.scope}</text>`
  - 新：`<text x="12" y="40">{text("範圍", "Scope")} {hoveredProgressPoint.scope}</text>`
- web/src/components/DashboardView.tsx:468
  - 舊：``${chartDate(point.timestamp, locale)}：范围 ${point.scope}，已开始 ${Math.max(0, point.started -`
  - 新：``${chartDate(point.timestamp, locale)}：範圍 ${point.scope}，已開始 ${Math.max(0, point.started -`

### 79. `视图` → `檢視`（6 次）

- web/src/App.tsx:3580
  - 舊：`<div className="view-tabs" aria-label={text("看板视图", "Board views")}>`
  - 新：`<div className="view-tabs" aria-label={text("看板檢視", "Board views")}>`
- web/src/App.tsx:3603
  - 舊：`{text("列表视图", "List")}`
  - 新：`{text("列表檢視", "List")}`
- web/src/App.tsx:3667
  - 舊：`? { day: "日视图", week: "周视图", month: "月视图" }[value]`
  - 新：`? { day: "日檢視", week: "周檢視", month: "月檢視" }[value]`
- web/src/App.tsx:3667
  - 舊：`? { day: "日视图", week: "周视图", month: "月视图" }[value]`
  - 新：`? { day: "日檢視", week: "周檢視", month: "月檢視" }[value]`
- web/src/App.tsx:3667
  - 舊：`? { day: "日视图", week: "周视图", month: "月视图" }[value]`
  - 新：`? { day: "日檢視", week: "周檢視", month: "月檢視" }[value]`
- web/src/components/TaskFilterMenu.tsx:461
  - 舊：`<div className="task-filter-section-label">{text("当前视图中无匹配", "No matches in this view")}</`
  - 新：`<div className="task-filter-section-label">{text("當前檢視中無匹配", "No matches in this view")}</`

### 80. `记录` → `記錄`（6 次）

- shared/taskboard-automation.mjs:101
  - 舊：`"跳过带 ssh-import 标签的议题：它们是历史 SSH 会话的导入记录，不是新工作，认领会重复启动旧会话。所有 todo 都带该标签时本轮直接结束，不改状态、不暂停自动化。`
  - 新：`"跳過帶 ssh-import 標籤的議題：它們是歷史 SSH 會話的匯入記錄，不是新工作，認領會重複啟動舊會話。所有 todo 都帶該標籤時本輪直接結束，不改狀態、不暫停自動化。`
- shared/taskboard-automation.mjs:114
  - 舊：`"确认旧会话 stale 后，必须先用 comment add 保存一条历史记录，并同时传 --thread-id、--binding-thread-id、--binding-co`
  - 新：`"確認舊會話 stale 後，必須先用 comment add 儲存一條歷史記錄，並同時傳 --thread-id、--binding-thread-id、--binding-co`
- shared/taskboard-automation.mjs:115
  - 舊：`"仅当 send_message_to_thread 成功，或 create_thread 成功返回远程 threadId，才视为远程 worker 已确认。未绑定议题在 crea`
  - 新：`"僅當 send_message_to_thread 成功，或 create_thread 成功返回遠端 threadId，才視為遠端 worker 已確認。未繫結議題在 crea`
- shared/taskboard-automation.mjs:116
  - 舊：`"新建远程任务成功后，使用 ownedVersion 和显式 --if-version 再次移动到 in_progress；必须用完整 binding 参数保存 create_th`
  - 新：`"新建遠端任務成功後，使用 ownedVersion 和顯式 --if-version 再次移動到 in_progress；必須用完整 binding 引數儲存 create_th`
- shared/taskboard-automation.mjs:117
  - 舊：`"使用 Codex wait_threads 等待远程会话时，目标必须使用任务保存的 threadBinding.threadId 和 threadBinding.codexHos`
  - 新：`"使用 Codex wait_threads 等待遠端會話時，目標必須使用任務儲存的 threadBinding.threadId 和 threadBinding.codexHos`
- web/src/components/AiChat.tsx:2858
  - 舊：`title={text("删除本地记录", "Delete local record")}`
  - 新：`title={text("刪除本地記錄", "Delete local record")}`

### 81. `这` → `這`（6 次）

- shared/taskboard-automation.mjs:109
  - 舊：`"先检查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
  - 新：`"先檢查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:121
  - 舊：``确认允许开始后，只有 threadId 和 threadBinding 都为空且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前认领。认领必须使用刚读取的 ve`
  - 新：``確認允許開始後，只有 threadId 和 threadBinding 都為空且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前認領。認領必須使用剛讀取的 v`
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `
- web/src/App.tsx:2228
  - 舊：``无法撤回这次操作：${errorMessage(error)}`,`
  - 新：``無法撤回這次操作：${errorMessage(error)}`,`
- web/src/App.tsx:4111
  - 舊：``该项目还有 ${projectDeleteIssueCount} 个议题（包含已归档议题）。请先移动或删除这些议题。`,`
  - 新：``該專案還有 ${projectDeleteIssueCount} 個議題（包含已歸檔議題）。請先移動或刪除這些議題。`,`

### 82. `键` → `鍵`（6 次）

- web/src/components/InlineMediaComposer.tsx:348
  - 舊：``${displayIdentifier} ${task.title}，按退格键或删除键移除`,`
  - 新：``${displayIdentifier} ${task.title}，按退格鍵或刪除鍵移除`,`
- web/src/components/InlineMediaComposer.tsx:348
  - 舊：``${displayIdentifier} ${task.title}，按退格键或删除键移除`,`
  - 新：``${displayIdentifier} ${task.title}，按退格鍵或刪除鍵移除`,`
- web/src/components/InlineMediaComposer.tsx:352
  - 舊：``${displayIdentifier}，按退格键或删除键移除`,`
  - 新：``${displayIdentifier}，按退格鍵或刪除鍵移除`,`
- web/src/components/InlineMediaComposer.tsx:352
  - 舊：``${displayIdentifier}，按退格键或删除键移除`,`
  - 新：``${displayIdentifier}，按退格鍵或刪除鍵移除`,`
- web/src/components/InlineMediaComposer.tsx:401
  - 舊：``${kind} ${segment.label}，按退格键或删除键移除`,`
  - 新：``${kind} ${segment.label}，按退格鍵或刪除鍵移除`,`
- web/src/components/InlineMediaComposer.tsx:401
  - 舊：``${kind} ${segment.label}，按退格键或删除键移除`,`
  - 新：``${kind} ${segment.label}，按退格鍵或刪除鍵移除`,`

### 83. `个议题` → `個議題`（5 次）

- web/src/App.tsx:4111
  - 舊：``该项目还有 ${projectDeleteIssueCount} 个议题（包含已归档议题）。请先移动或删除这些议题。`,`
  - 新：``該專案還有 ${projectDeleteIssueCount} 個議題（包含已歸檔議題）。請先移動或刪除這些議題。`,`
- web/src/components/DashboardView.tsx:723
  - 舊：``所有项目共有 ${tasks.length} 个议题，${completedTasks.length} 个已完成，${activeTasks.length} 个尚未结束；当前 $`
  - 新：``所有專案共有 ${tasks.length} 個議題，${completedTasks.length} 個已完成，${activeTasks.length} 個尚未結束；當前 $`
- web/src/components/DashboardView.tsx:761
  - 舊：`? `${projectCompletion.completedParents}/${projectCompletion.parentCount} 个顶层议题完成 · ${comp`
  - 新：`? `${projectCompletion.completedParents}/${projectCompletion.parentCount} 個頂層議題完成 · ${comp`
- web/src/components/DashboardView.tsx:944
  - 舊：``${contributionDateFormatter.format(day.date)} · ${day.count} 个议题更新`,`
  - 新：``${contributionDateFormatter.format(day.date)} · ${day.count} 個議題更新`,`
- web/src/components/OtherTasksPanel.tsx:256
  - 舊：`<span className="other-tasks-tab-count" aria-label={text(`${count} 个议题`, `${count} issues``
  - 新：`<span className="other-tasks-tab-count" aria-label={text(`${count} 個議題`, `${count} issues``

### 84. `仅` → `僅`（5 次）

- server/app.mjs:2012
  - 舊：`"Jira 连接当前仅支持本地数据模式，请先退出云端协作模式",`
  - 新：`"Jira 連線當前僅支援本地資料模式，請先退出雲端協作模式",`
- shared/taskboard-automation.mjs:107
  - 舊：``本自动化仅在本机作为任务面板控制器运行；实际开发必须派发到 Codex SSH 远程项目。导入项目的基础 identity 是 projectId=${JSON.stringif`
  - 新：``本自動化僅在本機作為任務面板控制器執行；實際開發必須派發到 Codex SSH 遠端專案。匯入專案的基礎 identity 是 projectId=${JSON.stringif`
- web/src/App.tsx:1031
  - 舊：`return { unavailableReason: text("仅可在 Codex App 中使用", "Available only in the Codex app") }`
  - 新：`return { unavailableReason: text("僅可在 Codex App 中使用", "Available only in the Codex app") }`
- web/src/App.tsx:1034
  - 舊：`return { unavailableReason: text("仅本地任务面板可用", "Available only on the local taskboard") };`
  - 新：`return { unavailableReason: text("僅本地任務面板可用", "Available only on the local taskboard") };`
- web/src/App.tsx:4080
  - 舊：`"仅空项目可以删除。删除后无法恢复。",`
  - 新：`"僅空專案可以刪除。刪除後無法恢復。",`

### 85. `仅当` → `僅當`（5 次）

- shared/taskboard-automation.mjs:112
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、绑定身份未变化、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、繫結身份未變化、未歸檔且描述和最新評論未變化時，用最`
- shared/taskboard-automation.mjs:114
  - 舊：`"确认旧会话 stale 后，必须先用 comment add 保存一条历史记录，并同时传 --thread-id、--binding-thread-id、--binding-co`
  - 新：`"確認舊會話 stale 後，必須先用 comment add 儲存一條歷史記錄，並同時傳 --thread-id、--binding-thread-id、--binding-co`
- shared/taskboard-automation.mjs:115
  - 舊：`"仅当 send_message_to_thread 成功，或 create_thread 成功返回远程 threadId，才视为远程 worker 已确认。未绑定议题在 crea`
  - 新：`"僅當 send_message_to_thread 成功，或 create_thread 成功返回遠端 threadId，才視為遠端 worker 已確認。未繫結議題在 crea`
- shared/taskboard-automation.mjs:116
  - 舊：`"新建远程任务成功后，使用 ownedVersion 和显式 --if-version 再次移动到 in_progress；必须用完整 binding 参数保存 create_th`
  - 新：`"新建遠端任務成功後，使用 ownedVersion 和顯式 --if-version 再次移動到 in_progress；必須用完整 binding 引數儲存 create_th`
- shared/taskboard-automation.mjs:122
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、未绑定其他会话、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、未繫結其他會話、未歸檔且描述和最新評論未變化時，用最`

### 86. `办` → `辦`（5 次）

- server/project-summary.mjs:9
  - 舊：`todo: "待办",`
  - 新：`todo: "待辦",`
- web/src/components/ProjectAutomationMenu.tsx:90
  - 舊：`? text("正在判断待办", "Checking todos")`
  - 新：`? text("正在判斷待辦", "Checking todos")`
- web/src/components/ProjectAutomationMenu.tsx:169
  - 舊：`<strong>{text("自动认领待办", "Auto-claim tasks")}</strong>`
  - 新：`<strong>{text("自動認領待辦", "Auto-claim tasks")}</strong>`
- web/src/components/ProjectAutomationMenu.tsx:309
  - 舊：`"当前待办任务都需要等待，已暂停本轮自动认领。新增可执行任务，或更新任务说明、最新评论后，将自动重新判断。",`
  - 新：`"當前待辦任務都需要等待，已暫停本輪自動認領。新增可執行任務，或更新任務說明、最新評論後，將自動重新判斷。",`
- web/src/components/ProjectAutomationMenu.tsx:313
  - 舊：`"正在确认待办任务是否可以开始，确认前暂停自动认领。",`
  - 新：`"正在確認待辦任務是否可以開始，確認前暫停自動認領。",`

### 87. `发` → `發`（5 次）

- server/jira-integration.mjs:197
  - 舊：`throw new ApiError(400, "JIRA_REDIRECT", "Jira 地址发生重定向，请填写最终访问地址");`
  - 新：`throw new ApiError(400, "JIRA_REDIRECT", "Jira 地址發生重定向，請填寫最終訪問地址");`
- shared/taskboard-automation.mjs:107
  - 舊：``本自动化仅在本机作为任务面板控制器运行；实际开发必须派发到 Codex SSH 远程项目。导入项目的基础 identity 是 projectId=${JSON.stringif`
  - 新：``本自動化僅在本機作為任務面板控制器執行；實際開發必須派發到 Codex SSH 遠端專案。匯入專案的基礎 identity 是 projectId=${JSON.stringif`
- shared/taskboard-automation.mjs:115
  - 舊：`"仅当 send_message_to_thread 成功，或 create_thread 成功返回远程 threadId，才视为远程 worker 已确认。未绑定议题在 crea`
  - 新：`"僅當 send_message_to_thread 成功，或 create_thread 成功返回遠端 threadId，才視為遠端 worker 已確認。未繫結議題在 crea`
- shared/taskboard-automation.mjs:116
  - 舊：`"新建远程任务成功后，使用 ownedVersion 和显式 --if-version 再次移动到 in_progress；必须用完整 binding 参数保存 create_th`
  - 新：`"新建遠端任務成功後，使用 ownedVersion 和顯式 --if-version 再次移動到 in_progress；必須用完整 binding 引數儲存 create_th`
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `

### 88. `开发` → `開發`（5 次）

- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:124
  - 舊：`"若议题已绑定 branch 或 worktree，必须在该议题绑定的开发上下文执行，避免并行 Agent 修改同一工作目录。",`
  - 新：`"若議題已繫結 branch 或 worktree，必須在該議題繫結的開發上下文執行，避免並行 Agent 修改同一工作目錄。",`
- web/src/components/TaskDetail.tsx:233
  - 舊：`developmentContext: ["开发上下文", "development context"],`
  - 新：`developmentContext: ["開發上下文", "development context"],`
- web/src/components/TaskDetail.tsx:1817
  - 舊：`<span className="detail-property-label">{text("开发上下文", "Development context")}</span>`
  - 新：`<span className="detail-property-label">{text("開發上下文", "Development context")}</span>`
- web/src/components/TaskDetail.tsx:1841
  - 舊：`ariaLabel={text("开发上下文", "Development context")}`
  - 新：`ariaLabel={text("開發上下文", "Development context")}`

### 89. `断` → `斷`（5 次）

- shared/taskboard-automation.mjs:102
  - 舊：`"每次仅处理一个符合依赖条件的 todo：选定后先用 issue get 读取最新议题内容，并用 comment list 读取全部评论。根据描述和最新评论判断是否允许开始；若其中`
  - 新：`"每次僅處理一個符合依賴條件的 todo：選定後先用 issue get 讀取最新議題內容，並用 comment list 讀取全部評論。根據描述和最新評論判斷是否允許開始；若其中`
- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`
- web/src/components/AiChat.tsx:1024
  - 舊：`? text("思考中断", "Thinking stopped")`
  - 新：`? text("思考中斷", "Thinking stopped")`
- web/src/components/ProjectAutomationMenu.tsx:90
  - 舊：`? text("正在判断待办", "Checking todos")`
  - 新：`? text("正在判斷待辦", "Checking todos")`
- web/src/components/ProjectAutomationMenu.tsx:309
  - 舊：`"当前待办任务都需要等待，已暂停本轮自动认领。新增可执行任务，或更新任务说明、最新评论后，将自动重新判断。",`
  - 新：`"當前待辦任務都需要等待，已暫停本輪自動認領。新增可執行任務，或更新任務說明、最新評論後，將自動重新判斷。",`

### 90. `机当` → `機當`（5 次）

- shared/taskboard-automation.mjs:107
  - 舊：``本自动化仅在本机作为任务面板控制器运行；实际开发必须派发到 Codex SSH 远程项目。导入项目的基础 identity 是 projectId=${JSON.stringif`
  - 新：``本自動化僅在本機作為任務面板控制器執行；實際開發必須派發到 Codex SSH 遠端專案。匯入專案的基礎 identity 是 projectId=${JSON.stringif`
- web/src/App.tsx:1051
  - 舊：`"已保存的 SSH 远程项目或主机当前不可用",`
  - 新：`"已儲存的 SSH 遠端專案或主機當前不可用",`
- web/src/App.tsx:2948
  - 舊：`"该对话绑定的 SSH 远程项目或主机当前不可用。",`
  - 新：`"該對話繫結的 SSH 遠端專案或主機當前不可用。",`
- web/src/App.tsx:3054
  - 舊：`"已保存的 SSH 远程项目或主机当前不可用。",`
  - 新：`"已儲存的 SSH 遠端專案或主機當前不可用。",`
- web/src/App.tsx:3068
  - 舊：`"已保存的 SSH 远程项目或主机当前不可用。",`
  - 新：`"已儲存的 SSH 遠端專案或主機當前不可用。",`

### 91. `来` → `來`（5 次）

- web/src/components/AiChat.tsx:2370
  - 舊：`"补全来源无效，请重新打开任务草稿",`
  - 新：`"補全來源無效，請重新開啟任務草稿",`
- web/src/components/AiChat.tsx:2385
  - 舊：`"补全来源已失效，请重新选择 Skill",`
  - 新：`"補全來源已失效，請重新選擇 Skill",`
- web/src/components/AiChat.tsx:3074
  - 舊：`? text("补全来源暂时不可用", "Completion sources are temporarily unavailable.")`
  - 新：`? text("補全來源暫時不可用", "Completion sources are temporarily unavailable.")`
- web/src/components/ComposerCompletionMenu.tsx:172
  - 舊：`<ul className="composer-completion-diagnostics" aria-label={text("来源状态", "Source status")}`
  - 新：`<ul className="composer-completion-diagnostics" aria-label={text("來源狀態", "Source status")}`
- web/src/components/InlineMediaComposer.tsx:1802
  - 舊：`"补全来源暂时不可用",`
  - 新：`"補全來源暫時不可用",`

### 92. `标` → `標`（5 次）

- shared/taskboard-automation.mjs:109
  - 舊：`"先检查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
  - 新：`"先檢查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
- shared/taskboard-automation.mjs:109
  - 舊：`"先检查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
  - 新：`"先檢查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
- shared/taskboard-automation.mjs:110
  - 舊：``未绑定议题必须先从上述精确远程项目映射解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
  - 新：``未繫結議題必須先從上述精確遠端專案對映解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
- shared/taskboard-automation.mjs:117
  - 舊：`"使用 Codex wait_threads 等待远程会话时，目标必须使用任务保存的 threadBinding.threadId 和 threadBinding.codexHos`
  - 新：`"使用 Codex wait_threads 等待遠端會話時，目標必須使用任務儲存的 threadBinding.threadId 和 threadBinding.codexHos`
- web/src/App.tsx:3064
  - 舊：`"目标 SSH worktree 未在保存的主机中添加或映射。",`
  - 新：`"目標 SSH worktree 未在儲存的主機中新增或對映。",`

### 93. `标题` → `標題`（5 次）

- server/project-summary.mjs:42
  - 舊：`"要求：只输出一段 60 至 120 字的简体中文；直接说明当前进展、主要风险或阻碍、下一步重点；不要使用标题、列表或 Markdown；不要调用工具。",`
  - 新：`"要求：只輸出一段 60 至 120 字的簡體中文；直接說明當前進展、主要風險或阻礙、下一步重點；不要使用標題、列表或 Markdown；不要呼叫工具。",`
- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- web/src/components/TaskDetail.tsx:227
  - 舊：`title: ["标题", "title"],`
  - 新：`title: ["標題", "title"],`
- web/src/components/TaskEditor.tsx:358
  - 舊：`"请为议题填写一个简短、明确的标题。",`
  - 新：`"請為議題填寫一個簡短、明確的標題。",`
- web/src/components/TaskEditor.tsx:504
  - 舊：`<span className="sr-only">{text("标题", "Title")}</span>`
  - 新：`<span className="sr-only">{text("標題", "Title")}</span>`

### 94. `档` → `件`（5 次）

- web/src/App.tsx:3620
  - 舊：`{text("项目文档", "Project Docs")}`
  - 新：`{text("專案文件", "Project Docs")}`
- web/src/components/ProjectReadmeView.tsx:129
  - 舊：`"项目文档已被其他协作者或 Agent 更新，请刷新后重试。",`
  - 新：`"專案文件已被其他協作者或 Agent 更新，請重新整理後重試。",`
- web/src/components/ProjectReadmeView.tsx:146
  - 舊：`<p>{text("正在加载项目文档…", "Loading Project Docs…")}</p>`
  - 新：`<p>{text("正在載入專案文件…", "Loading Project Docs…")}</p>`
- web/src/components/ProjectReadmeView.tsx:216
  - 舊：`ariaLabel={text("项目文档", "Project Docs")}`
  - 新：`ariaLabel={text("專案文件", "Project Docs")}`
- web/src/components/ProjectReadmeView.tsx:234
  - 舊：`aria-label={text("编辑项目文档", "Edit Project Docs")}`
  - 新：`aria-label={text("編輯專案文件", "Edit Project Docs")}`

### 95. `绑定议题` → `繫結議題`（5 次）

- shared/taskboard-automation.mjs:109
  - 舊：`"先检查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
  - 新：`"先檢查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
- shared/taskboard-automation.mjs:110
  - 舊：``未绑定议题必须先从上述精确远程项目映射解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
  - 新：``未繫結議題必須先從上述精確遠端專案對映解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:114
  - 舊：`"确认旧会话 stale 后，必须先用 comment add 保存一条历史记录，并同时传 --thread-id、--binding-thread-id、--binding-co`
  - 新：`"確認舊會話 stale 後，必須先用 comment add 儲存一條歷史記錄，並同時傳 --thread-id、--binding-thread-id、--binding-co`
- shared/taskboard-automation.mjs:115
  - 舊：`"仅当 send_message_to_thread 成功，或 create_thread 成功返回远程 threadId，才视为远程 worker 已确认。未绑定议题在 crea`
  - 新：`"僅當 send_message_to_thread 成功，或 create_thread 成功返回遠端 threadId，才視為遠端 worker 已確認。未繫結議題在 crea`

### 96. `赖` → `賴`（5 次）

- shared/taskboard-automation.mjs:100
  - 舊：`"从返回的 todo 中只选择依赖已完成的议题：relations.blockedBy 为空，或其中每个依赖的 status 都严格等于 done。无依赖的 todo 仍可并行处理`
  - 新：`"從返回的 todo 中只選擇依賴已完成的議題：relations.blockedBy 為空，或其中每個依賴的 status 都嚴格等於 done。無依賴的 todo 仍可並行處理`
- shared/taskboard-automation.mjs:100
  - 舊：`"从返回的 todo 中只选择依赖已完成的议题：relations.blockedBy 为空，或其中每个依赖的 status 都严格等于 done。无依赖的 todo 仍可并行处理`
  - 新：`"從返回的 todo 中只選擇依賴已完成的議題：relations.blockedBy 為空，或其中每個依賴的 status 都嚴格等於 done。無依賴的 todo 仍可並行處理`
- shared/taskboard-automation.mjs:100
  - 舊：`"从返回的 todo 中只选择依赖已完成的议题：relations.blockedBy 为空，或其中每个依赖的 status 都严格等于 done。无依赖的 todo 仍可并行处理`
  - 新：`"從返回的 todo 中只選擇依賴已完成的議題：relations.blockedBy 為空，或其中每個依賴的 status 都嚴格等於 done。無依賴的 todo 仍可並行處理`
- shared/taskboard-automation.mjs:100
  - 舊：`"从返回的 todo 中只选择依赖已完成的议题：relations.blockedBy 为空，或其中每个依赖的 status 都严格等于 done。无依赖的 todo 仍可并行处理`
  - 新：`"從返回的 todo 中只選擇依賴已完成的議題：relations.blockedBy 為空，或其中每個依賴的 status 都嚴格等於 done。無依賴的 todo 仍可並行處理`
- shared/taskboard-automation.mjs:103
  - 舊：`"完成 issue get 和 comment list 后、移动状态前，必须再次运行 issue get，并复核 relations.blockedBy 仍为空或其中每个依赖的 `
  - 新：`"完成 issue get 和 comment list 後、移動狀態前，必須再次執行 issue get，並複核 relations.blockedBy 仍為空或其中每個依賴的 `

### 97. `过` → `過`（5 次）

- server/jira-config.mjs:53
  - 舊：`"Jira 用户名不能为空、不能包含冒号，且不能超过 254 个字符",`
  - 新：`"Jira 使用者名稱不能為空、不能包含冒號，且不能超過 254 個字元",`
- server/jira-config.mjs:59
  - 舊：`"Jira 密码不能为空且不能超过 4096 个字符",`
  - 新：`"Jira 密碼不能為空且不能超過 4096 個字元",`
- server/jira-config.mjs:79
  - 舊：`"Jira 项目名称或 Key 不能为空、不能包含控制字符，且不能超过 128 个字符",`
  - 新：`"Jira 專案名稱或 Key 不能為空、不能包含控制字元，且不能超過 128 個字元",`
- web/src/components/DashboardView.tsx:935
  - 舊：`<div className="dashboard-contribution-grid" aria-label={text("过去一年议题贡献图", "Issue contribu`
  - 新：`<div className="dashboard-contribution-grid" aria-label={text("過去一年議題貢獻圖", "Issue contribu`
- web/src/components/InlineMediaComposer.tsx:1398
  - 舊：``“${oversized.name}” 超过 25 MB，无法上传。`,`
  - 新：``“${oversized.name}” 超過 25 MB，無法上傳。`,`

### 98. `项目总结` → `專案總結`（5 次）

- server/project-summary.mjs:41
  - 舊：`"你是 Codex。请根据下面的任务面板快照，为项目负责人写一段项目总结。",`
  - 新：`"你是 Codex。請根據下面的任務面板快照，為專案負責人寫一段專案總結。",`
- server/project-summary.mjs:140
  - 舊：`if (!generatedSummary) throw new Error("Codex 没有返回项目总结");`
  - 新：`if (!generatedSummary) throw new Error("Codex 沒有返回專案總結");`
- web/src/components/DashboardView.tsx:270
  - 舊：`<section className="dashboard-codex-summary" aria-label={text("Codex 项目总结", "Codex project`
  - 新：`<section className="dashboard-codex-summary" aria-label={text("Codex 專案總結", "Codex project`
- web/src/components/DashboardView.tsx:274
  - 舊：`aria-label={summaryReady ? summary : text("Codex 正在整理项目总结", "Codex is preparing the projec`
  - 新：`aria-label={summaryReady ? summary : text("Codex 正在整理專案總結", "Codex is preparing the projec`
- web/src/components/DashboardView.tsx:733
  - 舊：`? text("Codex 暂时无法生成项目总结。", "Codex cannot generate the project summary now.")`
  - 新：`? text("Codex 暫時無法生成專案總結。", "Codex cannot generate the project summary now.")`

### 99. `临时` → `臨時`（4 次）

- web/src/App.tsx:1171
  - 舊：`project.id === GLOBAL_PROJECT_ID ? text("临时任务", "Temporary tasks") : project.name,`
  - 新：`project.id === GLOBAL_PROJECT_ID ? text("臨時任務", "Temporary tasks") : project.name,`
- web/src/App.tsx:1183
  - 舊：`? text("临时任务", "Temporary tasks")`
  - 新：`? text("臨時任務", "Temporary tasks")`
- web/src/App.tsx:1203
  - 舊：`? text("临时任务", "Temporary tasks")`
  - 新：`? text("臨時任務", "Temporary tasks")`
- web/src/App.tsx:3364
  - 舊：`? text("临时任务", "Temporary tasks")`
  - 新：`? text("臨時任務", "Temporary tasks")`

### 100. `从` → `從`（4 次）

- server/app.mjs:2958
  - 舊：`throw new ApiError(409, "JIRA_DELETE_UNAVAILABLE", "Jira 任务不能从 Taskboard 永久删除");`
  - 新：`throw new ApiError(409, "JIRA_DELETE_UNAVAILABLE", "Jira 任務不能從 Taskboard 永久刪除");`
- shared/taskboard-automation.mjs:100
  - 舊：`"从返回的 todo 中只选择依赖已完成的议题：relations.blockedBy 为空，或其中每个依赖的 status 都严格等于 done。无依赖的 todo 仍可并行处理`
  - 新：`"從返回的 todo 中只選擇依賴已完成的議題：relations.blockedBy 為空，或其中每個依賴的 status 都嚴格等於 done。無依賴的 todo 仍可並行處理`
- shared/taskboard-automation.mjs:110
  - 舊：``未绑定议题必须先从上述精确远程项目映射解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
  - 新：``未繫結議題必須先從上述精確遠端專案對映解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
- web/src/components/TaskDetail.tsx:1363
  - 舊：`将{fieldLabel}从`
  - 新：`將{fieldLabel}從`

### 101. `对话历` → `對話歷`（4 次）

- web/src/components/AiChat.tsx:2796
  - 舊：`aria-label={text("对话历史", "Chat history")}`
  - 新：`aria-label={text("對話歷史", "Chat history")}`
- web/src/components/AiChat.tsx:2798
  - 舊：`title={text("对话历史", "Chat history")}`
  - 新：`title={text("對話歷史", "Chat history")}`
- web/src/components/AiChat.tsx:2828
  - 舊：`<div className="ai-chat-history" aria-label={text("对话历史", "Chat history")}>`
  - 新：`<div className="ai-chat-history" aria-label={text("對話歷史", "Chat history")}>`
- web/src/components/AiChat.tsx:2830
  - 舊：`<strong>{text("对话历史", "Chat history")}</strong>`
  - 新：`<strong>{text("對話歷史", "Chat history")}</strong>`

### 102. `并结` → `並結`（4 次）

- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:115
  - 舊：`"仅当 send_message_to_thread 成功，或 create_thread 成功返回远程 threadId，才视为远程 worker 已确认。未绑定议题在 crea`
  - 新：`"僅當 send_message_to_thread 成功，或 create_thread 成功返回遠端 threadId，才視為遠端 worker 已確認。未繫結議題在 crea`
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `

### 103. `归档议题` → `歸檔議題`（4 次）

- web/src/App.tsx:4111
  - 舊：``该项目还有 ${projectDeleteIssueCount} 个议题（包含已归档议题）。请先移动或删除这些议题。`,`
  - 新：``該專案還有 ${projectDeleteIssueCount} 個議題（包含已歸檔議題）。請先移動或刪除這些議題。`,`
- web/src/components/OtherTasksPanel.tsx:124
  - 舊：`: text("没有已归档议题。", "There are no archived issues.")}`
  - 新：`: text("沒有已歸檔議題。", "There are no archived issues.")}`
- web/src/components/OtherTasksPanel.tsx:344
  - 舊：`? text("没有已归档议题。", "There are no archived issues.")`
  - 新：`? text("沒有已歸檔議題。", "There are no archived issues.")`
- web/src/components/TaskContextMenu.tsx:431
  - 舊：`label={text("归档议题", "Archive issue")}`
  - 新：`label={text("歸檔議題", "Archive issue")}`

### 104. `抢占` → `搶佔`（4 次）

- shared/taskboard-automation.mjs:112
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、绑定身份未变化、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、繫結身份未變化、未歸檔且描述和最新評論未變化時，用最`
- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:122
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、未绑定其他会话、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、未繫結其他會話、未歸檔且描述和最新評論未變化時，用最`
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `

### 105. `数据` → `資料`（4 次）

- server/app.mjs:2012
  - 舊：`"Jira 连接当前仅支持本地数据模式，请先退出云端协作模式",`
  - 新：`"Jira 連線當前僅支援本地資料模式，請先退出雲端協作模式",`
- server/jira-integration.mjs:210
  - 舊：`throw new ApiError(502, "INVALID_JIRA_RESPONSE", "Jira 返回了无效的 JSON 数据");`
  - 新：`throw new ApiError(502, "INVALID_JIRA_RESPONSE", "Jira 返回了無效的 JSON 資料");`
- web/src/api.ts:127
  - 舊：`"暂时无法读取 Taskboard 数据。面板会自动重试，请稍后再试。",`
  - 新：`"暫時無法讀取 Taskboard 資料。面板會自動重試，請稍後再試。",`
- web/src/components/DashboardView.tsx:911
  - 舊：`<div className="dashboard-empty">{text("当前没有角色数据", "No role data")}</div>`
  - 新：`<div className="dashboard-empty">{text("當前沒有角色資料", "No role data")}</div>`

### 106. `暂时` → `暫時`（4 次）

- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `
- web/src/components/AiChat.tsx:3074
  - 舊：`? text("补全来源暂时不可用", "Completion sources are temporarily unavailable.")`
  - 新：`? text("補全來源暫時不可用", "Completion sources are temporarily unavailable.")`
- web/src/components/InlineMediaComposer.tsx:1802
  - 舊：`"补全来源暂时不可用",`
  - 新：`"補全來源暫時不可用",`

### 107. `极` → `極`（4 次）

- web/src/components/AiChat.tsx:270
  - 舊：`xhigh: ["极高", "Extra high"],`
  - 新：`xhigh: ["極高", "Extra high"],`
- web/src/components/AiChat.tsx:272
  - 舊：`ultra: ["极高", "Ultra"],`
  - 新：`ultra: ["極高", "Ultra"],`
- web/src/components/ProjectAutomationMenu.tsx:48
  - 舊：`xhigh: ["极高 (xhigh)", "Extra high (xhigh)"],`
  - 新：`xhigh: ["極高 (xhigh)", "Extra high (xhigh)"],`
- web/src/components/ProjectAutomationMenu.tsx:50
  - 舊：`ultra: ["极高 (ultra)", "Ultra"],`
  - 新：`ultra: ["極高 (ultra)", "Ultra"],`

### 108. `查看` → `檢視`（4 次）

- web/src/components/AiChat.tsx:886
  - 舊：`return { kind: "lines", summary: text("查看任务", "View tasks"), value: lines };`
  - 新：`return { kind: "lines", summary: text("檢視任務", "View tasks"), value: lines };`
- web/src/components/AiChat.tsx:907
  - 舊：`if (typeof event.data?.command === "string" && event.data.command.trim()) return text("查看命`
  - 新：`if (typeof event.data?.command === "string" && event.data.command.trim()) return text("檢視命`
- web/src/components/AiChat.tsx:909
  - 舊：`if (typeof event.data?.path === "string" && event.data.path.trim()) return text("查看路径", "V`
  - 新：`if (typeof event.data?.path === "string" && event.data.path.trim()) return text("檢視路徑", "V`
- web/src/components/TaskConversationMenu.tsx:112
  - 舊：`? text(`查看 ${conversations.length} 个对话`, `View ${conversations.length} conversations`)`
  - 新：`? text(`檢視 ${conversations.length} 個對話`, `View ${conversations.length} conversations`)`

### 109. `消` → `訊`（4 次）

- web/src/App.tsx:1890
  - 舊：`"Taskboard 消息桥已关闭",`
  - 新：`"Taskboard 訊息橋已關閉",`
- web/src/components/AiChat.tsx:2990
  - 舊：`aria-label={text("发送给 Codex 的消息", "Message to Codex")}`
  - 新：`aria-label={text("傳送給 Codex 的訊息", "Message to Codex")}`
- web/src/components/AiChat.tsx:3328
  - 舊：`aria-label={text("发送消息", "Send message")}`
  - 新：`aria-label={text("傳送訊息", "Send message")}`
- web/src/components/AiChat.tsx:3349
  - 舊：`"本次消息允许 Codex 访问工作区之外的文件和命令。确认只对本次发送生效。",`
  - 新：`"本次訊息允許 Codex 訪問工作區之外的檔案和命令。確認只對本次傳送生效。",`

### 110. `符` → `元`（4 次）

- server/jira-config.mjs:53
  - 舊：`"Jira 用户名不能为空、不能包含冒号，且不能超过 254 个字符",`
  - 新：`"Jira 使用者名稱不能為空、不能包含冒號，且不能超過 254 個字元",`
- server/jira-config.mjs:59
  - 舊：`"Jira 密码不能为空且不能超过 4096 个字符",`
  - 新：`"Jira 密碼不能為空且不能超過 4096 個字元",`
- server/jira-config.mjs:79
  - 舊：`"Jira 项目名称或 Key 不能为空、不能包含控制字符，且不能超过 128 个字符",`
  - 新：`"Jira 專案名稱或 Key 不能為空、不能包含控制字元，且不能超過 128 個字元",`
- server/jira-config.mjs:79
  - 舊：`"Jira 项目名称或 Key 不能为空、不能包含控制字符，且不能超过 128 个字符",`
  - 新：`"Jira 專案名稱或 Key 不能為空、不能包含控制字元，且不能超過 128 個字元",`

### 111. `索议题` → `尋議題`（4 次）

- web/src/App.tsx:3625
  - 舊：`<div className={`search-field${search ? " has-value" : ""}`} title={text("搜索议题 (/)", "Sear`
  - 新：`<div className={`search-field${search ? " has-value" : ""}`} title={text("搜尋議題 (/)", "Sear`
- web/src/App.tsx:3630
  - 舊：`aria-label={text("搜索议题", "Search issues")}`
  - 新：`aria-label={text("搜尋議題", "Search issues")}`
- web/src/App.tsx:3633
  - 舊：`placeholder={text("搜索议题…", "Search issues…")}`
  - 新：`placeholder={text("搜尋議題…", "Search issues…")}`
- web/src/components/IssueRelations.tsx:86
  - 舊：`placeholder={text("搜索议题…", "Search issues…")}`
  - 新：`placeholder={text("搜尋議題…", "Search issues…")}`

### 112. `继续` → `繼續`（4 次）

- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`
- shared/taskboard-automation.mjs:116
  - 舊：`"新建远程任务成功后，使用 ownedVersion 和显式 --if-version 再次移动到 in_progress；必须用完整 binding 参数保存 create_th`
  - 新：`"新建遠端任務成功後，使用 ownedVersion 和顯式 --if-version 再次移動到 in_progress；必須用完整 binding 引數儲存 create_th`
- shared/taskboard-automation.mjs:121
  - 舊：``确认允许开始后，只有 threadId 和 threadBinding 都为空且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前认领。认领必须使用刚读取的 ve`
  - 新：``確認允許開始後，只有 threadId 和 threadBinding 都為空且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前認領。認領必須使用剛讀取的 v`
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `

### 113. `编辑` → `編輯`（4 次）

- web/src/components/AiChat.tsx:255
  - 舊：`"read-only": ["编辑外部文件和使用互联网时始终询问", "Always ask before editing external files or using the `
  - 新：`"read-only": ["編輯外部檔案和使用網際網路時始終詢問", "Always ask before editing external files or using the`
- web/src/components/TaskContextMenu.tsx:356
  - 舊：`label={text("在编辑器中管理…", "Manage in editor…")}`
  - 新：`label={text("在編輯器中管理…", "Manage in editor…")}`
- web/src/components/TaskDetail.tsx:1414
  - 舊：`{text("已编辑", "Edited")}`
  - 新：`{text("已編輯", "Edited")}`
- web/src/components/TaskEditor.tsx:484
  - 舊：`? text("收起编辑器", "Collapse editor")`
  - 新：`? text("收起編輯器", "Collapse editor")`

### 114. `议题标题` → `議題標題`（4 次）

- web/src/components/TaskContextMenu.tsx:404
  - 舊：`text("议题标题已复制。", "Issue title copied."),`
  - 新：`text("議題標題已複製。", "Issue title copied."),`
- web/src/components/TaskDetail.tsx:788
  - 舊：`onError(["议题标题不能为空。", "Issue title cannot be empty."]);`
  - 新：`onError(["議題標題不能為空。", "Issue title cannot be empty."]);`
- web/src/components/TaskDetail.tsx:1080
  - 舊：`aria-label={text("议题标题", "Issue title")}`
  - 新：`aria-label={text("議題標題", "Issue title")}`
- web/src/components/TaskEditor.tsx:505
  - 舊：`<textarea ref={titleRef} rows={1} value={title} onChange={(event) => setTitle(event.target`
  - 新：`<textarea ref={titleRef} rows={1} value={title} onChange={(event) => setTitle(event.target`

### 115. `询参数` → `詢引數`（4 次）

- server/app.mjs:2001
  - 舊：`throw new ApiError(400, "UNKNOWN_QUERY_PARAMETER", "Jira 连接接口不接受查询参数");`
  - 新：`throw new ApiError(400, "UNKNOWN_QUERY_PARAMETER", "Jira 連線介面不接受查詢引數");`
- server/app.mjs:2047
  - 舊：`throw new ApiError(400, "UNKNOWN_QUERY_PARAMETER", "Jira 同步接口不接受查询参数");`
  - 新：`throw new ApiError(400, "UNKNOWN_QUERY_PARAMETER", "Jira 同步介面不接受查詢引數");`
- server/jira-config.mjs:19
  - 舊：`"Jira 地址必须使用 http 或 https，且不能包含账号、查询参数或片段",`
  - 新：`"Jira 地址必須使用 http 或 https，且不能包含賬號、查詢引數或片段",`
- server/jira-config.mjs:37
  - 舊：`"Jira 地址必须使用 http 或 https，且不能包含账号、查询参数或片段",`
  - 新：`"Jira 地址必須使用 http 或 https，且不能包含賬號、查詢引數或片段",`

### 116. `远程` → `遠端`（4 次）

- shared/taskboard-automation.mjs:115
  - 舊：`"仅当 send_message_to_thread 成功，或 create_thread 成功返回远程 threadId，才视为远程 worker 已确认。未绑定议题在 crea`
  - 新：`"僅當 send_message_to_thread 成功，或 create_thread 成功返回遠端 threadId，才視為遠端 worker 已確認。未繫結議題在 crea`
- shared/taskboard-automation.mjs:116
  - 舊：`"新建远程任务成功后，使用 ownedVersion 和显式 --if-version 再次移动到 in_progress；必须用完整 binding 参数保存 create_th`
  - 新：`"新建遠端任務成功後，使用 ownedVersion 和顯式 --if-version 再次移動到 in_progress；必須用完整 binding 引數儲存 create_th`
- shared/taskboard-automation.mjs:116
  - 舊：`"新建远程任务成功后，使用 ownedVersion 和显式 --if-version 再次移动到 in_progress；必须用完整 binding 参数保存 create_th`
  - 新：`"新建遠端任務成功後，使用 ownedVersion 和顯式 --if-version 再次移動到 in_progress；必須用完整 binding 引數儲存 create_th`
- shared/taskboard-automation.mjs:117
  - 舊：`"使用 Codex wait_threads 等待远程会话时，目标必须使用任务保存的 threadBinding.threadId 和 threadBinding.codexHos`
  - 新：`"使用 Codex wait_threads 等待遠端會話時，目標必須使用任務儲存的 threadBinding.threadId 和 threadBinding.codexHos`

### 117. `选` → `選`（4 次）

- shared/taskboard-automation.mjs:102
  - 舊：`"每次仅处理一个符合依赖条件的 todo：选定后先用 issue get 读取最新议题内容，并用 comment list 读取全部评论。根据描述和最新评论判断是否允许开始；若其中`
  - 新：`"每次僅處理一個符合依賴條件的 todo：選定後先用 issue get 讀取最新議題內容，並用 comment list 讀取全部評論。根據描述和最新評論判斷是否允許開始；若其中`
- web/src/components/JiraConnectionDialog.tsx:93
  - 舊：`<span>{text("Jira 项目（名称或 Key，可多选）", "Jira projects (name or key, multiple allowed)")}</spa`
  - 新：`<span>{text("Jira 專案（名稱或 Key，可多選）", "Jira projects (name or key, multiple allowed)")}</spa`
- web/src/components/TaskEditor.tsx:701
  - 舊：`<button className={relationMenu === "subIssue" ? "is-open" : undefined} type="button" role`
  - 新：`<button className={relationMenu === "subIssue" ? "is-open" : undefined} type="button" role`
- web/src/components/TaskEditor.tsx:703
  - 舊：`<button className={relationMenu === "related" ? "is-open" : undefined} type="button" role=`
  - 新：`<button className={relationMenu === "related" ? "is-open" : undefined} type="button" role=`

### 118. `风险` → `風險`（4 次）

- server/project-summary.mjs:42
  - 舊：`"要求：只输出一段 60 至 120 字的简体中文；直接说明当前进展、主要风险或阻碍、下一步重点；不要使用标题、列表或 Markdown；不要调用工具。",`
  - 新：`"要求：只輸出一段 60 至 120 字的簡體中文；直接說明當前進展、主要風險或阻礙、下一步重點；不要使用標題、列表或 Markdown；不要呼叫工具。",`
- web/src/components/AiChat.tsx:256
  - 舊：`"workspace-write": ["仅对检测到的风险操作请求批准", "Ask only for operations that are detected as risky"`
  - 新：`"workspace-write": ["僅對檢測到的風險操作請求批准", "Ask only for operations that are detected as risky"`
- web/src/components/DashboardView.tsx:729
  - 舊：`"Codex 正在整理当前项目的进展、风险和下一步重点…",`
  - 新：`"Codex 正在整理當前專案的進展、風險和下一步重點…",`
- web/src/components/DashboardView.tsx:735
  - 舊：`"Codex 正在整理当前项目的进展、风险和下一步重点…",`
  - 新：`"Codex 正在整理當前專案的進展、風險和下一步重點…",`

### 119. `代码` → `程式碼`（3 次）

- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`
- shared/taskboard-automation.mjs:121
  - 舊：``确认允许开始后，只有 threadId 和 threadBinding 都为空且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前认领。认领必须使用刚读取的 ve`
  - 新：``確認允許開始後，只有 threadId 和 threadBinding 都為空且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前認領。認領必須使用剛讀取的 v`
- web/src/components/TaskEditor.tsx:630
  - 舊：`ariaLabel={text("代码分支或 Worktree", "Code branch or worktree")}`
  - 新：`ariaLabel={text("程式碼分支或 Worktree", "Code branch or worktree")}`

### 120. `会` → `會`（3 次）

- web/src/api.ts:127
  - 舊：`"暂时无法读取 Taskboard 数据。面板会自动重试，请稍后再试。",`
  - 新：`"暫時無法讀取 Taskboard 資料。面板會自動重試，請稍後再試。",`
- web/src/components/AiChat.tsx:2922
  - 舊：`"Codex 会在新对话创建时记住当前项目。",`
  - 新：`"Codex 會在新對話建立時記住當前專案。",`
- web/src/components/JiraConnectionDialog.tsx:87
  - 舊：`"HTTP 会在内网中以可读取形式传输账号密码。",`
  - 新：`"HTTP 會在內網中以可讀取形式傳輸賬號密碼。",`

### 121. `余风险` → `餘風險`（3 次）

- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:117
  - 舊：`"使用 Codex wait_threads 等待远程会话时，目标必须使用任务保存的 threadBinding.threadId 和 threadBinding.codexHos`
  - 新：`"使用 Codex wait_threads 等待遠端會話時，目標必須使用任務儲存的 threadBinding.threadId 和 threadBinding.codexHos`
- shared/taskboard-automation.mjs:125
  - 舊：`"执行完成并验证后，先用 comment add 记录关键改动、验证结果、执行结果和剩余风险，再使用 ownedVersion、显式 --if-version 和认领时保存的完整 `
  - 新：`"執行完成並驗證後，先用 comment add 記錄關鍵改動、驗證結果、執行結果和剩餘風險，再使用 ownedVersion、顯式 --if-version 和認領時儲存的完整 `

### 122. `关系` → `關係`（3 次）

- web/src/App.tsx:2527
  - 舊：`...(relationWriteFailed ? [{ zh: "关系", en: "relations" }] : []),`
  - 新：`...(relationWriteFailed ? [{ zh: "關係", en: "relations" }] : []),`
- web/src/components/IssueRelations.tsx:448
  - 舊：`<h2 id="relations-heading">{text("关系", "Relations")}</h2>`
  - 新：`<h2 id="relations-heading">{text("關係", "Relations")}</h2>`
- web/src/components/TaskDetail.tsx:238
  - 舊：`relation: ["关系", "relation"],`
  - 新：`relation: ["關係", "relation"],`

### 123. `关议题` → `關議題`（3 次）

- web/src/components/IssueRelations.tsx:433
  - 舊：`{ type: "related", field: "related", chineseLabel: "相关议题", englishLabel: "Related issues",`
  - 新：`{ type: "related", field: "related", chineseLabel: "相關議題", englishLabel: "Related issues",`
- web/src/components/IssueRelations.tsx:433
  - 舊：`{ type: "related", field: "related", chineseLabel: "相关议题", englishLabel: "Related issues",`
  - 新：`{ type: "related", field: "related", chineseLabel: "相關議題", englishLabel: "Related issues",`
- web/src/components/TaskDetail.tsx:245
  - 舊：`related: ["相关议题", "Related issue"],`
  - 新：`related: ["相關議題", "Related issue"],`

### 124. `冲` → `衝`（3 次）

- shared/taskboard-automation.mjs:109
  - 舊：`"先检查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
  - 新：`"先檢查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
- shared/taskboard-automation.mjs:112
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、绑定身份未变化、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、繫結身份未變化、未歸檔且描述和最新評論未變化時，用最`
- shared/taskboard-automation.mjs:122
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、未绑定其他会话、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、未繫結其他會話、未歸檔且描述和最新評論未變化時，用最`

### 125. `则` → `則`（3 次）

- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `
- web/src/components/JiraConnectionDialog.tsx:107
  - 舊：`placeholder={connection?.configured ? text("留空则保持不变", "Leave blank to keep unchanged") : "`
  - 新：`placeholder={connection?.configured ? text("留空則保持不變", "Leave blank to keep unchanged") : "`
- web/src/components/JiraConnectionDialog.tsx:119
  - 舊：`placeholder={connection?.configured ? text("留空则保持不变", "Leave blank to keep unchanged") : "`
  - 新：`placeholder={connection?.configured ? text("留空則保持不變", "Leave blank to keep unchanged") : "`

### 126. `务状态` → `務狀態`（3 次）

- web/src/App.tsx:3769
  - 舊：`"让 Codex 检查当前项目目录对应的对话，并整理任务状态。",`
  - 新：`"讓 Codex 檢查當前專案目錄對應的對話，並整理任務狀態。",`
- web/src/App.tsx:3789
  - 舊：`{text("导入当前项目任务状态", "Import current project task status")}`
  - 新：`{text("匯入當前專案任務狀態", "Import current project task status")}`
- web/src/components/OtherTasksPanel.tsx:234
  - 舊：`aria-label={text("其他任务状态", "Other issue statuses")}`
  - 新：`aria-label={text("其他任務狀態", "Other issue statuses")}`

### 127. `启` → `啟`（3 次）

- web/src/components/ProjectAutomationMenu.tsx:191
  - 舊：`<span>{text("根据额度启用/关闭", "Use quota limits")}</span>`
  - 新：`<span>{text("根據額度啟用/關閉", "Use quota limits")}</span>`
- web/src/components/TaskFilterMenu.tsx:563
  - 舊：`? text(`筛选议题，已启用 ${activeCount} 个条件`, `Filter issues, ${activeCount} active`)`
  - 新：`? text(`篩選議題，已啟用 ${activeCount} 個條件`, `Filter issues, ${activeCount} active`)`
- web/src/components/TaskFilterMenu.tsx:568
  - 舊：`? text(`已启用 ${activeCount} 个筛选条件 (F)`, `${activeCount} active filters (F)`)`
  - 新：`? text(`已啟用 ${activeCount} 個篩選條件 (F)`, `${activeCount} active filters (F)`)`

### 128. `响应` → `響應`（3 次）

- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`
- shared/taskboard-automation.mjs:116
  - 舊：`"新建远程任务成功后，使用 ownedVersion 和显式 --if-version 再次移动到 in_progress；必须用完整 binding 参数保存 create_th`
  - 新：`"新建遠端任務成功後，使用 ownedVersion 和顯式 --if-version 再次移動到 in_progress；必須用完整 binding 引數儲存 create_th`
- web/src/App.tsx:1337
  - 舊：`"Codex 自动化没有响应，请稍后重试",`
  - 新：`"Codex 自動化沒有響應，請稍後重試",`

### 129. `导` → `匯`（3 次）

- shared/taskboard-automation.mjs:101
  - 舊：`"跳过带 ssh-import 标签的议题：它们是历史 SSH 会话的导入记录，不是新工作，认领会重复启动旧会话。所有 todo 都带该标签时本轮直接结束，不改状态、不暂停自动化。`
  - 新：`"跳過帶 ssh-import 標籤的議題：它們是歷史 SSH 會話的匯入記錄，不是新工作，認領會重複啟動舊會話。所有 todo 都帶該標籤時本輪直接結束，不改狀態、不暫停自動化。`
- shared/taskboard-automation.mjs:107
  - 舊：``本自动化仅在本机作为任务面板控制器运行；实际开发必须派发到 Codex SSH 远程项目。导入项目的基础 identity 是 projectId=${JSON.stringif`
  - 新：``本自動化僅在本機作為任務面板控制器執行；實際開發必須派發到 Codex SSH 遠端專案。匯入專案的基礎 identity 是 projectId=${JSON.stringif`
- web/src/App.tsx:3789
  - 舊：`{text("导入当前项目任务状态", "Import current project task status")}`
  - 新：`{text("匯入當前專案任務狀態", "Import current project task status")}`

### 130. `局` → `域`（3 次）

- server/database.mjs:818
  - 舊：`VALUES ('local', '全局', NULL, 1, ?, ?)`
  - 新：`VALUES ('local', '全域', NULL, 1, ?, ?)`
- server/database.mjs:823
  - 舊：`SET name = '全局', workspace_path = NULL, updated_at = ?`
  - 新：`SET name = '全域', workspace_path = NULL, updated_at = ?`
- server/database.mjs:824
  - 舊：`WHERE id = 'local' AND (name != '全局' OR workspace_path IS NOT NULL)`
  - 新：`WHERE id = 'local' AND (name != '全域' OR workspace_path IS NOT NULL)`

### 131. `录` → `錄`（3 次）

- server/app.mjs:2356
  - 舊：`"Jira 标签目录由同步管理，不能在 Taskboard 中删除",`
  - 新：`"Jira 標籤目錄由同步管理，不能在 Taskboard 中刪除",`
- shared/taskboard-automation.mjs:124
  - 舊：`"若议题已绑定 branch 或 worktree，必须在该议题绑定的开发上下文执行，避免并行 Agent 修改同一工作目录。",`
  - 新：`"若議題已繫結 branch 或 worktree，必須在該議題繫結的開發上下文執行，避免並行 Agent 修改同一工作目錄。",`
- web/src/App.tsx:977
  - 舊：`: text("无法读取 Codex 模型目录", "Could not load the Codex model catalog."));`
  - 新：`: text("無法讀取 Codex 模型目錄", "Could not load the Codex model catalog."));`

### 132. `扫` → `掃`（3 次）

- shared/taskboard-automation.mjs:115
  - 舊：`"仅当 send_message_to_thread 成功，或 create_thread 成功返回远程 threadId，才视为远程 worker 已确认。未绑定议题在 crea`
  - 新：`"僅當 send_message_to_thread 成功，或 create_thread 成功返回遠端 threadId，才視為遠端 worker 已確認。未繫結議題在 crea`
- web/src/components/TaskDetail.tsx:1824
  - 舊：`? text("正在扫描 Git…", "Scanning Git…")`
  - 新：`? text("正在掃描 Git…", "Scanning Git…")`
- web/src/components/TaskEditor.tsx:614
  - 舊：`? text("正在扫描 Git…", "Scanning Git…")`
  - 新：`? text("正在掃描 Git…", "Scanning Git…")`

### 133. `旧` → `舊`（3 次）

- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:114
  - 舊：`"确认旧会话 stale 后，必须先用 comment add 保存一条历史记录，并同时传 --thread-id、--binding-thread-id、--binding-co`
  - 新：`"確認舊會話 stale 後，必須先用 comment add 儲存一條歷史記錄，並同時傳 --thread-id、--binding-thread-id、--binding-co`
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `

### 134. `旧会话` → `舊會話`（3 次）

- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`
- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `

### 135. `时传` → `時傳`（3 次）

- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`
- shared/taskboard-automation.mjs:114
  - 舊：`"确认旧会话 stale 后，必须先用 comment add 保存一条历史记录，并同时传 --thread-id、--binding-thread-id、--binding-co`
  - 新：`"確認舊會話 stale 後，必須先用 comment add 儲存一條歷史記錄，並同時傳 --thread-id、--binding-thread-id、--binding-co`
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `

### 136. `暂时无` → `暫時無`（3 次）

- web/src/api.ts:127
  - 舊：`"暂时无法读取 Taskboard 数据。面板会自动重试，请稍后再试。",`
  - 新：`"暫時無法讀取 Taskboard 資料。面板會自動重試，請稍後再試。",`
- web/src/api.ts:131
  - 舊：`"暂时无法连接 Taskboard 服务，请稍后重试。",`
  - 新：`"暫時無法連線 Taskboard 服務，請稍後重試。",`
- web/src/components/DashboardView.tsx:733
  - 舊：`? text("Codex 暂时无法生成项目总结。", "Codex cannot generate the project summary now.")`
  - 新：`? text("Codex 暫時無法生成專案總結。", "Codex cannot generate the project summary now.")`

### 137. `检` → `檢`（3 次）

- shared/taskboard-automation.mjs:109
  - 舊：`"先检查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
  - 新：`"先檢查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
- web/src/App.tsx:3769
  - 舊：`"让 Codex 检查当前项目目录对应的对话，并整理任务状态。",`
  - 新：`"讓 Codex 檢查當前專案目錄對應的對話，並整理任務狀態。",`
- web/src/App.tsx:3782
  - 舊：`"只检查当前项目目录对应的 Codex 对话。请将其中已完成、处理中和待执行的任务整理并导入当前项目的 Taskboard。",`
  - 新：`"只檢查當前專案目錄對應的 Codex 對話。請將其中已完成、處理中和待執行的任務整理並匯入當前專案的 Taskboard。",`

### 138. `点` → `點`（3 次）

- server/project-summary.mjs:42
  - 舊：`"要求：只输出一段 60 至 120 字的简体中文；直接说明当前进展、主要风险或阻碍、下一步重点；不要使用标题、列表或 Markdown；不要调用工具。",`
  - 新：`"要求：只輸出一段 60 至 120 字的簡體中文；直接說明當前進展、主要風險或阻礙、下一步重點；不要使用標題、列表或 Markdown；不要呼叫工具。",`
- web/src/components/DashboardView.tsx:729
  - 舊：`"Codex 正在整理当前项目的进展、风险和下一步重点…",`
  - 新：`"Codex 正在整理當前專案的進展、風險和下一步重點…",`
- web/src/components/DashboardView.tsx:735
  - 舊：`"Codex 正在整理当前项目的进展、风险和下一步重点…",`
  - 新：`"Codex 正在整理當前專案的進展、風險和下一步重點…",`

### 139. `现` → `現`（3 次）

- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:114
  - 舊：`"确认旧会话 stale 后，必须先用 comment add 保存一条历史记录，并同时传 --thread-id、--binding-thread-id、--binding-co`
  - 新：`"確認舊會話 stale 後，必須先用 comment add 儲存一條歷史記錄，並同時傳 --thread-id、--binding-thread-id、--binding-co`
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `

### 140. `盖` → `蓋`（3 次）

- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:115
  - 舊：`"仅当 send_message_to_thread 成功，或 create_thread 成功返回远程 threadId，才视为远程 worker 已确认。未绑定议题在 crea`
  - 新：`"僅當 send_message_to_thread 成功，或 create_thread 成功返回遠端 threadId，才視為遠端 worker 已確認。未繫結議題在 crea`
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `

### 141. `础` → `礎`（3 次）

- shared/taskboard-automation.mjs:107
  - 舊：``本自动化仅在本机作为任务面板控制器运行；实际开发必须派发到 Codex SSH 远程项目。导入项目的基础 identity 是 projectId=${JSON.stringif`
  - 新：``本自動化僅在本機作為任務面板控制器執行；實際開發必須派發到 Codex SSH 遠端專案。匯入專案的基礎 identity 是 projectId=${JSON.stringif`
- shared/taskboard-automation.mjs:110
  - 舊：``未绑定议题必须先从上述精确远程项目映射解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
  - 新：``未繫結議題必須先從上述精確遠端專案對映解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
- shared/taskboard-automation.mjs:110
  - 舊：``未绑定议题必须先从上述精确远程项目映射解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
  - 新：``未繫結議題必須先從上述精確遠端專案對映解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`

### 142. `离` → `離`（3 次）

- web/src/components/TaskDetail.tsx:222
  - 舊：`return `${context.branch ?? text("分离 HEAD", "detached")} · ${folder}`;`
  - 新：`return `${context.branch ?? text("分離 HEAD", "detached")} · ${folder}`;`
- web/src/components/TaskDetail.tsx:280
  - 舊：`return `${context.branch ?? text("分离 HEAD", "detached")}${folder ? ` · ${folder}` : ""}`;`
  - 新：`return `${context.branch ?? text("分離 HEAD", "detached")}${folder ? ` · ${folder}` : ""}`;`
- web/src/components/TaskEditor.tsx:152
  - 舊：`return `${context.branch ?? text("分离 HEAD", "detached")} · ${folder}`;`
  - 新：`return `${context.branch ?? text("分離 HEAD", "detached")} · ${folder}`;`

### 143. `稳` → `穩`（3 次）

- server/jira-config.mjs:114
  - 舊：`throw new JiraConfigError("INVALID_JIRA_CONFIG", "Jira 配置缺少稳定实例身份");`
  - 新：`throw new JiraConfigError("INVALID_JIRA_CONFIG", "Jira 配置缺少穩定例項身份");`
- server/jira-integration.mjs:82
  - 舊：`throw new ApiError(502, "INVALID_JIRA_ORIGIN", "Jira 未返回稳定的实例身份");`
  - 新：`throw new ApiError(502, "INVALID_JIRA_ORIGIN", "Jira 未返回穩定的例項身份");`
- server/jira-integration.mjs:438
  - 舊：`throw new ApiError(409, "JIRA_NOT_CONFIGURED", "Jira 尚未完成稳定身份配置");`
  - 新：`throw new ApiError(409, "JIRA_NOT_CONFIGURED", "Jira 尚未完成穩定身份配置");`

### 144. `筛选议题` → `篩選議題`（3 次）

- web/src/components/TaskFilterMenu.tsx:563
  - 舊：`? text(`筛选议题，已启用 ${activeCount} 个条件`, `Filter issues, ${activeCount} active`)`
  - 新：`? text(`篩選議題，已啟用 ${activeCount} 個條件`, `Filter issues, ${activeCount} active`)`
- web/src/components/TaskFilterMenu.tsx:564
  - 舊：`: text("筛选议题", "Filter issues")}`
  - 新：`: text("篩選議題", "Filter issues")}`
- web/src/components/TaskFilterMenu.tsx:569
  - 舊：`: text("筛选议题 (F)", "Filter issues (F)")}`
  - 新：`: text("篩選議題 (F)", "Filter issues (F)")}`

### 145. `编辑评论` → `編輯評論`（3 次）

- web/src/components/TaskDetail.tsx:1438
  - 舊：`{text("编辑评论", "Edit comment")}`
  - 新：`{text("編輯評論", "Edit comment")}`
- web/src/components/TaskDetail.tsx:1467
  - 舊：`placeholder={text("编辑评论", "Edit comment")}`
  - 新：`placeholder={text("編輯評論", "Edit comment")}`
- web/src/components/TaskDetail.tsx:1468
  - 舊：`ariaLabel={text("编辑评论", "Edit comment")}`
  - 新：`ariaLabel={text("編輯評論", "Edit comment")}`

### 146. `议题属` → `議題屬`（3 次）

- web/src/components/IssueListView.tsx:98
  - 舊：`<span className="issue-list-metadata" aria-label={text("议题属性", "Issue properties")}>`
  - 新：`<span className="issue-list-metadata" aria-label={text("議題屬性", "Issue properties")}>`
- web/src/components/TaskCard.tsx:544
  - 舊：`<div className="card-properties" aria-label={text("议题属性", "Issue properties")}>`
  - 新：`<div className="card-properties" aria-label={text("議題屬性", "Issue properties")}>`
- web/src/components/TaskDetail.tsx:1664
  - 舊：`<aside className="issue-properties" aria-label={text("议题属性", "Issue properties")}>`
  - 新：`<aside className="issue-properties" aria-label={text("議題屬性", "Issue properties")}>`

### 147. `许` → `許`（3 次）

- shared/taskboard-automation.mjs:116
  - 舊：`"新建远程任务成功后，使用 ownedVersion 和显式 --if-version 再次移动到 in_progress；必须用完整 binding 参数保存 create_th`
  - 新：`"新建遠端任務成功後，使用 ownedVersion 和顯式 --if-version 再次移動到 in_progress；必須用完整 binding 引數儲存 create_th`
- web/src/components/AiChat.tsx:3347
  - 舊：`<strong id="ai-chat-confirm-title">{text("允许完全访问？", "Allow full access?")}</strong>`
  - 新：`<strong id="ai-chat-confirm-title">{text("允許完全訪問？", "Allow full access?")}</strong>`
- web/src/components/AiChat.tsx:3349
  - 舊：`"本次消息允许 Codex 访问工作区之外的文件和命令。确认只对本次发送生效。",`
  - 新：`"本次訊息允許 Codex 訪問工作區之外的檔案和命令。確認只對本次傳送生效。",`

### 148. `许开` → `許開`（3 次）

- shared/taskboard-automation.mjs:102
  - 舊：`"每次仅处理一个符合依赖条件的 todo：选定后先用 issue get 读取最新议题内容，并用 comment list 读取全部评论。根据描述和最新评论判断是否允许开始；若其中`
  - 新：`"每次僅處理一個符合依賴條件的 todo：選定後先用 issue get 讀取最新議題內容，並用 comment list 讀取全部評論。根據描述和最新評論判斷是否允許開始；若其中`
- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`
- shared/taskboard-automation.mjs:121
  - 舊：``确认允许开始后，只有 threadId 和 threadBinding 都为空且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前认领。认领必须使用刚读取的 ve`
  - 新：``確認允許開始後，只有 threadId 和 threadBinding 都為空且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前認領。認領必須使用剛讀取的 v`

### 149. `说` → `說`（3 次）

- server/project-summary.mjs:42
  - 舊：`"要求：只输出一段 60 至 120 字的简体中文；直接说明当前进展、主要风险或阻碍、下一步重点；不要使用标题、列表或 Markdown；不要调用工具。",`
  - 新：`"要求：只輸出一段 60 至 120 字的簡體中文；直接說明當前進展、主要風險或阻礙、下一步重點；不要使用標題、列表或 Markdown；不要呼叫工具。",`
- shared/taskboard-automation.mjs:109
  - 舊：`"先检查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
  - 新：`"先檢查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
- shared/taskboard-automation.mjs:115
  - 舊：`"仅当 send_message_to_thread 成功，或 create_thread 成功返回远程 threadId，才视为远程 worker 已确认。未绑定议题在 crea`
  - 新：`"僅當 send_message_to_thread 成功，或 create_thread 成功返回遠端 threadId，才視為遠端 worker 已確認。未繫結議題在 crea`

### 150. `账号` → `賬號`（3 次）

- server/jira-config.mjs:19
  - 舊：`"Jira 地址必须使用 http 或 https，且不能包含账号、查询参数或片段",`
  - 新：`"Jira 地址必須使用 http 或 https，且不能包含賬號、查詢引數或片段",`
- server/jira-config.mjs:37
  - 舊：`"Jira 地址必须使用 http 或 https，且不能包含账号、查询参数或片段",`
  - 新：`"Jira 地址必須使用 http 或 https，且不能包含賬號、查詢引數或片段",`
- web/src/components/JiraConnectionDialog.tsx:126
  - 舊：`<p>{text("当前账号：", "Current account: ")}{connection.displayName}</p>`
  - 新：`<p>{text("當前賬號：", "Current account: ")}{connection.displayName}</p>`

### 151. `还没` → `還沒`（3 次）

- web/src/App.tsx:1057
  - 舊：`"任务面板还没有读取到 Skill 路径",`
  - 新：`"任務面板還沒有讀取到 Skill 路徑",`
- web/src/App.tsx:1097
  - 舊：`"任务面板还没有读取到 Skill 路径",`
  - 新：`"任務面板還沒有讀取到 Skill 路徑",`
- web/src/components/AiChat.tsx:2866
  - 舊：`<p>{text("还没有本地对话", "No local chats yet")}</p>`
  - 新：`<p>{text("還沒有本地對話", "No local chats yet")}</p>`

### 152. `远程会话` → `遠端會話`（3 次）

- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:117
  - 舊：`"使用 Codex wait_threads 等待远程会话时，目标必须使用任务保存的 threadBinding.threadId 和 threadBinding.codexHos`
  - 新：`"使用 Codex wait_threads 等待遠端會話時，目標必須使用任務儲存的 threadBinding.threadId 和 threadBinding.codexHos`
- shared/taskboard-automation.mjs:117
  - 舊：`"使用 Codex wait_threads 等待远程会话时，目标必须使用任务保存的 threadBinding.threadId 和 threadBinding.codexHos`
  - 新：`"使用 Codex wait_threads 等待遠端會話時，目標必須使用任務儲存的 threadBinding.threadId 和 threadBinding.codexHos`

### 153. `选项` → `選項`（3 次）

- server/jira-integration.mjs:379
  - 舊：`"Jira 中没有可映射到该优先级的选项",`
  - 新：`"Jira 中沒有可對映到該優先順序的選項",`
- web/src/components/AiChat.tsx:3120
  - 舊：`{text("没有匹配的可选项", "No matching completions")}`
  - 新：`{text("沒有匹配的可選項", "No matching completions")}`
- web/src/components/ComposerCompletionMenu.tsx:169
  - 舊：`{text("没有匹配的可选项", "No matching completions")}`
  - 新：`{text("沒有匹配的可選項", "No matching completions")}`

### 154. `错误` → `錯誤`（3 次）

- shared/taskboard-automation.mjs:112
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、绑定身份未变化、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、繫結身份未變化、未歸檔且描述和最新評論未變化時，用最`
- shared/taskboard-automation.mjs:115
  - 舊：`"仅当 send_message_to_thread 成功，或 create_thread 成功返回远程 threadId，才视为远程 worker 已确认。未绑定议题在 crea`
  - 新：`"僅當 send_message_to_thread 成功，或 create_thread 成功返回遠端 threadId，才視為遠端 worker 已確認。未繫結議題在 crea`
- shared/taskboard-automation.mjs:122
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、未绑定其他会话、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、未繫結其他會話、未歸檔且描述和最新評論未變化時，用最`

### 155. `项` → `專案`（3 次）

- shared/taskboard-automation.mjs:128
  - 舊：``[$manage-taskboard](${request.skillPath}) e-taskboard 每 ${request.intervalMinutes} 分钟检查任务`
  - 新：``[$manage-taskboard](${request.skillPath}) e-taskboard 每 ${request.intervalMinutes} 分鐘檢查任務`
- web/src/App.tsx:3769
  - 舊：`"让 Codex 检查当前项目目录对应的对话，并整理任务状态。",`
  - 新：`"讓 Codex 檢查當前專案目錄對應的對話，並整理任務狀態。",`
- web/src/App.tsx:3782
  - 舊：`"只检查当前项目目录对应的 Codex 对话。请将其中已完成、处理中和待执行的任务整理并导入当前项目的 Taskboard。",`
  - 新：`"只檢查當前專案目錄對應的 Codex 對話。請將其中已完成、處理中和待執行的任務整理並匯入當前專案的 Taskboard。",`

### 156. `须显` → `須顯`（3 次）

- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`
- shared/taskboard-automation.mjs:117
  - 舊：`"使用 Codex wait_threads 等待远程会话时，目标必须使用任务保存的 threadBinding.threadId 和 threadBinding.codexHos`
  - 新：`"使用 Codex wait_threads 等待遠端會話時，目標必須使用任務儲存的 threadBinding.threadId 和 threadBinding.codexHos`
- shared/taskboard-automation.mjs:121
  - 舊：``确认允许开始后，只有 threadId 和 threadBinding 都为空且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前认领。认领必须使用刚读取的 ve`
  - 新：``確認允許開始後，只有 threadId 和 threadBinding 都為空且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前認領。認領必須使用剛讀取的 v`

### 157. `严` → `嚴`（2 次）

- shared/taskboard-automation.mjs:100
  - 舊：`"从返回的 todo 中只选择依赖已完成的议题：relations.blockedBy 为空，或其中每个依赖的 status 都严格等于 done。无依赖的 todo 仍可并行处理`
  - 新：`"從返回的 todo 中只選擇依賴已完成的議題：relations.blockedBy 為空，或其中每個依賴的 status 都嚴格等於 done。無依賴的 todo 仍可並行處理`
- shared/taskboard-automation.mjs:103
  - 舊：`"完成 issue get 和 comment list 后、移动状态前，必须再次运行 issue get，并复核 relations.blockedBy 仍为空或其中每个依赖的 `
  - 新：`"完成 issue get 和 comment list 後、移動狀態前，必須再次執行 issue get，並複核 relations.blockedBy 仍為空或其中每個依賴的 `

### 158. `个对话` → `個對話`（2 次）

- web/src/components/TaskConversationMenu.tsx:112
  - 舊：`? text(`查看 ${conversations.length} 个对话`, `View ${conversations.length} conversations`)`
  - 新：`? text(`檢視 ${conversations.length} 個對話`, `View ${conversations.length} conversations`)`
- web/src/components/TaskConversationMenu.tsx:119
  - 舊：`? text(`${conversations.length} 个对话`, `${conversations.length} conversations`)`
  - 新：`? text(`${conversations.length} 個對話`, `${conversations.length} conversations`)`

### 159. `于` → `立於`（2 次）

- web/src/components/IssueListView.tsx:163
  - 舊：``创建于 ${new Date(task.createdAt).toLocaleString(locale)}`,`
  - 新：``建立於 ${new Date(task.createdAt).toLocaleString(locale)}`,`
- web/src/components/TaskDetail.tsx:1925
  - 舊：``创建于 ${exactTime(currentTask.createdAt, locale)}`,`
  - 新：``建立於 ${exactTime(currentTask.createdAt, locale)}`,`

### 160. `关` → `關`（2 次）

- web/src/components/DashboardView.tsx:821
  - 舊：`<header><span>{text("需要关注（未读、阻塞）", "Needs attention (unread, blocked)")}</span></header>`
  - 新：`<header><span>{text("需要關注（未讀、阻塞）", "Needs attention (unread, blocked)")}</span></header>`
- web/src/components/DashboardView.tsx:837
  - 舊：`<div className="dashboard-empty">{text("当前没有需要关注的议题", "No issues need attention")}</div>`
  - 新：`<div className="dashboard-empty">{text("當前沒有需要關注的議題", "No issues need attention")}</div>`

### 161. `关闭结` → `關閉結`（2 次）

- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `

### 162. `刚读` → `剛讀`（2 次）

- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`
- shared/taskboard-automation.mjs:121
  - 舊：``确认允许开始后，只有 threadId 和 threadBinding 都为空且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前认领。认领必须使用刚读取的 ve`
  - 新：``確認允許開始後，只有 threadId 和 threadBinding 都為空且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前認領。認領必須使用剛讀取的 v`

### 163. `务会话` → `務會話`（2 次）

- shared/taskboard-automation.mjs:100
  - 舊：`"从返回的 todo 中只选择依赖已完成的议题：relations.blockedBy 为空，或其中每个依赖的 status 都严格等于 done。无依赖的 todo 仍可并行处理`
  - 新：`"從返回的 todo 中只選擇依賴已完成的議題：relations.blockedBy 為空，或其中每個依賴的 status 都嚴格等於 done。無依賴的 todo 仍可並行處理`
- shared/taskboard-automation.mjs:130
  - 舊：``开始时先运行 ${taskctlCommand} issue list --project ${request.taskboardProjectId} --status todo`
  - 新：``開始時先執行 ${taskctlCommand} issue list --project ${request.taskboardProjectId} --status todo`

### 164. `务对话` → `務對話`（2 次）

- web/src/components/TaskConversationMenu.tsx:22
  - 舊：`: text("任务对话 · 复制恢复命令", "Task conversation · Copy resume command");`
  - 新：`: text("任務對話 · 複製恢復命令", "Task conversation · Copy resume command");`
- web/src/components/TaskConversationMenu.tsx:26
  - 舊：`: text("任务对话", "Task conversation");`
  - 新：`: text("任務對話", "Task conversation");`

### 165. `务进` → `務進`（2 次）

- web/src/components/AiChat.tsx:801
  - 舊：`todo: ["任务进度", "Task progress"],`
  - 新：`todo: ["任務進度", "Task progress"],`
- web/src/components/AiChat.tsx:802
  - 舊：`todo_list: ["任务进度", "Task progress"],`
  - 新：`todo_list: ["任務進度", "Task progress"],`

### 166. `协` → `協`（2 次）

- server/app.mjs:2012
  - 舊：`"Jira 连接当前仅支持本地数据模式，请先退出云端协作模式",`
  - 新：`"Jira 連線當前僅支援本地資料模式，請先退出雲端協作模式",`
- web/src/components/ProjectReadmeView.tsx:129
  - 舊：`"项目文档已被其他协作者或 Agent 更新，请刷新后重试。",`
  - 新：`"專案文件已被其他協作者或 Agent 更新，請重新整理後重試。",`

### 167. `历` → `歷`（2 次）

- shared/taskboard-automation.mjs:101
  - 舊：`"跳过带 ssh-import 标签的议题：它们是历史 SSH 会话的导入记录，不是新工作，认领会重复启动旧会话。所有 todo 都带该标签时本轮直接结束，不改状态、不暂停自动化。`
  - 新：`"跳過帶 ssh-import 標籤的議題：它們是歷史 SSH 會話的匯入記錄，不是新工作，認領會重複啟動舊會話。所有 todo 都帶該標籤時本輪直接結束，不改狀態、不暫停自動化。`
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `

### 168. `后` → `整理後`（2 次）

- web/src/components/ProjectReadmeView.tsx:129
  - 舊：`"项目文档已被其他协作者或 Agent 更新，请刷新后重试。",`
  - 新：`"專案文件已被其他協作者或 Agent 更新，請重新整理後重試。",`
- web/src/components/TaskDetail.tsx:152
  - 舊：`"该议题已在其他位置更新，请刷新后重试。",`
  - 新：`"該議題已在其他位置更新，請重新整理後重試。",`

### 169. `复制议题` → `複製議題`（2 次）

- web/src/components/TaskContextMenu.tsx:394
  - 舊：`label={text("复制议题 ID", "Copy issue ID")}`
  - 新：`label={text("複製議題 ID", "Copy issue ID")}`
- web/src/components/TaskDetail.tsx:1694
  - 舊：``复制议题 ID ${displayIdentifier}`,`
  - 新：``複製議題 ID ${displayIdentifier}`,`

### 170. `实` → `實`（2 次）

- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`
- shared/taskboard-automation.mjs:121
  - 舊：``确认允许开始后，只有 threadId 和 threadBinding 都为空且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前认领。认领必须使用刚读取的 ve`
  - 新：``確認允許開始後，只有 threadId 和 threadBinding 都為空且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前認領。認領必須使用剛讀取的 v`

### 171. `对话打开` → `對話開啟`（2 次）

- web/src/components/TaskContextMenu.tsx:418
  - 舊：`label={text("在新对话打开", "Open in new conversation")}`
  - 新：`label={text("在新對話開啟", "Open in new conversation")}`
- web/src/components/TaskDetail.tsx:1675
  - 舊：`: text("在新对话打开", "Open in new conversation")}</span>`
  - 新：`: text("在新對話開啟", "Open in new conversation")}</span>`

### 172. `尽` → `盡`（2 次）

- web/src/components/ProjectAutomationMenu.tsx:212
  - 舊：``额度已用尽，预计 ${formatResetTime(quota.resetsAt, locale)} 恢复`,`
  - 新：``額度已用盡，預計 ${formatResetTime(quota.resetsAt, locale)} 恢復`,`
- web/src/components/ProjectAutomationMenu.tsx:215
  - 舊：`: text("额度已用尽，自动认领已暂停", "Quota is exhausted. Auto-claim is paused.")`
  - 新：`: text("額度已用盡，自動認領已暫停", "Quota is exhausted. Auto-claim is paused.")`

### 173. `属` → `屬`（2 次）

- web/src/components/TaskDetail.tsx:1722
  - 舊：`<h2>{text("属性", "Properties")}</h2>`
  - 新：`<h2>{text("屬性", "Properties")}</h2>`
- web/src/components/TaskEditor.tsx:685
  - 舊：`<button className="property-control property-more" type="button" aria-label={text("更多属性", `
  - 新：`<button className="property-control property-more" type="button" aria-label={text("更多屬性", `

### 174. `属于当` → `屬於當`（2 次）

- server/jira-integration.mjs:450
  - 舊：`"此任务不属于当前 Jira 连接，请重新同步后再操作",`
  - 新：`"此任務不屬於當前 Jira 連線，請重新同步後再操作",`
- server/jira-integration.mjs:502
  - 舊：`"此任务不属于当前 Jira 连接，请重新同步后再操作",`
  - 新：`"此任務不屬於當前 Jira 連線，請重新同步後再操作",`

### 175. `并报` → `並報`（2 次）

- shared/taskboard-automation.mjs:112
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、绑定身份未变化、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、繫結身份未變化、未歸檔且描述和最新評論未變化時，用最`
- shared/taskboard-automation.mjs:122
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、未绑定其他会话、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、未繫結其他會話、未歸檔且描述和最新評論未變化時，用最`

### 176. `并显` → `並顯`（2 次）

- shared/taskboard-automation.mjs:121
  - 舊：``确认允许开始后，只有 threadId 和 threadBinding 都为空且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前认领。认领必须使用刚读取的 ve`
  - 新：``確認允許開始後，只有 threadId 和 threadBinding 都為空且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前認領。認領必須使用剛讀取的 v`
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `

### 177. `开标题区` → `開標題區`（2 次）

- web/src/components/GanttView.tsx:509
  - 舊：`? text("展开标题区域", "Expand title area")`
  - 新：`? text("展開標題區域", "Expand title area")`
- web/src/components/GanttView.tsx:513
  - 舊：`? text("展开标题区域", "Expand title area")`
  - 新：`? text("展開標題區域", "Expand title area")`

### 178. `循环` → `迴圈`（2 次）

- shared/taskboard-automation.mjs:112
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、绑定身份未变化、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、繫結身份未變化、未歸檔且描述和最新評論未變化時，用最`
- shared/taskboard-automation.mjs:122
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、未绑定其他会话、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、未繫結其他會話、未歸檔且描述和最新評論未變化時，用最`

### 179. `打开该` → `開啟該`（2 次）

- web/src/App.tsx:2963
  - 舊：`"请在 Codex App 中打开该 SSH 远程对话。",`
  - 新：`"請在 Codex App 中開啟該 SSH 遠端對話。",`
- web/src/App.tsx:3132
  - 舊：`"请在 Codex App 中打开该 SSH 远程项目的新对话。",`
  - 新：`"請在 Codex App 中開啟該 SSH 遠端專案的新對話。",`

### 180. `持` → `援`（2 次）

- server/app.mjs:2012
  - 舊：`"Jira 连接当前仅支持本地数据模式，请先退出云端协作模式",`
  - 新：`"Jira 連線當前僅支援本地資料模式，請先退出雲端協作模式",`
- web/src/components/InlineMediaComposer.tsx:390
  - 舊：`: text("不支持的引用", "Unsupported reference");`
  - 新：`: text("不支援的引用", "Unsupported reference");`

### 181. `换` → `換`（2 次）

- shared/taskboard-automation.mjs:109
  - 舊：`"先检查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
  - 新：`"先檢查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
- web/src/components/IssueRelations.tsx:318
  - 舊：`? text("更换父议题", "Change parent issue")`
  - 新：`? text("更換父議題", "Change parent issue")`

### 182. `换项目` → `換專案`（2 次）

- web/src/App.tsx:3416
  - 舊：`aria-label={text("切换项目", "Switch project")}`
  - 新：`aria-label={text("切換專案", "Switch project")}`
- web/src/App.tsx:3430
  - 舊：`<span>{text("切换项目", "Switch project")}</span>`
  - 新：`<span>{text("切換專案", "Switch project")}</span>`

### 183. `据` → `據`（2 次）

- server/project-summary.mjs:41
  - 舊：`"你是 Codex。请根据下面的任务面板快照，为项目负责人写一段项目总结。",`
  - 新：`"你是 Codex。請根據下面的任務面板快照，為專案負責人寫一段專案總結。",`
- shared/taskboard-automation.mjs:102
  - 舊：`"每次仅处理一个符合依赖条件的 todo：选定后先用 issue get 读取最新议题内容，并用 comment list 读取全部评论。根据描述和最新评论判断是否允许开始；若其中`
  - 新：`"每次僅處理一個符合依賴條件的 todo：選定後先用 issue get 讀取最新議題內容，並用 comment list 讀取全部評論。根據描述和最新評論判斷是否允許開始；若其中`

### 184. `时间` → `立時間`（2 次）

- web/src/components/BoardCardDisplayMenu.tsx:208
  - 舊：`<span>{text("创建时间", "Creation date")}</span>`
  - 新：`<span>{text("建立時間", "Creation date")}</span>`
- web/src/components/BoardCardDisplayMenu.tsx:213
  - 舊：`aria-label={text("显示创建时间", "Show creation date")}`
  - 新：`aria-label={text("顯示建立時間", "Show creation date")}`

### 185. `暂无` → `暫無`（2 次）

- web/src/components/DashboardView.tsx:762
  - 舊：`: "暂无可计算的议题",`
  - 新：`: "暫無可計算的議題",`
- web/src/components/TaskContextMenu.tsx:352
  - 舊：`<MenuItem label={text("暂无可用标签", "No labels available")} disabled />`
  - 新：`<MenuItem label={text("暫無可用標籤", "No labels available")} disabled />`

### 186. `暂无议题` → `暫無議題`（2 次）

- web/src/App.tsx:3892
  - 舊：`: text("暂无议题", "No issues")}`
  - 新：`: text("暫無議題", "No issues")}`
- web/src/components/OtherTasksPanel.tsx:339
  - 舊：`: text("暂无议题", "No issues")}</strong>`
  - 新：`: text("暫無議題", "No issues")}</strong>`

### 187. `机侧会暂` → `機側會暫`（2 次）

- shared/taskboard-automation.mjs:130
  - 舊：``开始时先运行 ${taskctlCommand} issue list --project ${request.taskboardProjectId} --status todo`
  - 新：``開始時先執行 ${taskctlCommand} issue list --project ${request.taskboardProjectId} --status todo`
- shared/taskboard-automation.mjs:132
  - 舊：``本次处理或交接后，再次运行 ${taskctlCommand} issue list --project ${request.taskboardProjectId} --stat`
  - 新：``本次處理或交接後，再次執行 ${taskctlCommand} issue list --project ${request.taskboardProjectId} --stat`

### 188. `查看对话` → `檢視對話`（2 次）

- web/src/components/TaskDetail.tsx:368
  - 舊：`title={text("查看对话", "View conversation")}`
  - 新：`title={text("檢視對話", "View conversation")}`
- web/src/components/TaskDetail.tsx:372
  - 舊：`<strong>{text("查看对话", "View conversation")}</strong>`
  - 新：`<strong>{text("檢視對話", "View conversation")}</strong>`

### 189. `查看文件` → `檢視檔案`（2 次）

- web/src/components/AiChat.tsx:880
  - 舊：`return { kind: "lines", summary: text("查看文件", "View files"), value: visibleFiles };`
  - 新：`return { kind: "lines", summary: text("檢視檔案", "View files"), value: visibleFiles };`
- web/src/components/AiChat.tsx:910
  - 舊：`if (Array.isArray(event.data?.files)) return text("查看文件", "View files");`
  - 新：`if (Array.isArray(event.data?.files)) return text("檢視檔案", "View files");`

### 190. `查看详` → `檢視詳`（2 次）

- web/src/components/AiChat.tsx:908
  - 舊：`if (typeof event.data?.detail === "string" && event.data.detail.trim()) return text("查看详情"`
  - 新：`if (typeof event.data?.detail === "string" && event.data.detail.trim()) return text("檢視詳情"`
- web/src/components/AiChat.tsx:911
  - 舊：`return text("查看详情", "View details");`
  - 新：`return text("檢視詳情", "View details");`

### 191. `标状态` → `標狀態`（2 次）

- server/jira-integration.mjs:343
  - 舊：``Jira 当前工作流不能将 ${issueKey} 移到目标状态`,`
  - 新：``Jira 當前工作流不能將 ${issueKey} 移到目標狀態`,`
- server/jira-integration.mjs:351
  - 舊：``Jira 有多个工作流操作可将 ${issueKey} 移到目标状态，请在 Jira 中选择`,`
  - 新：``Jira 有多個工作流操作可將 ${issueKey} 移到目標狀態，請在 Jira 中選擇`,`

### 192. `标签` → `立標籤`（2 次）

- web/src/components/LabelPicker.tsx:120
  - 舊：`aria-label={text("选择或创建标签", "Select or create labels")}`
  - 新：`aria-label={text("選擇或建立標籤", "Select or create labels")}`
- web/src/components/LabelPicker.tsx:147
  - 舊：`<div className="composer-popover label-popover" role="dialog" aria-label={text("选择或创建标签", `
  - 新：`<div className="composer-popover label-popover" role="dialog" aria-label={text("選擇或建立標籤", `

### 193. `标记为` → `標記為`（2 次）

- shared/taskboard-automation.mjs:117
  - 舊：`"使用 Codex wait_threads 等待远程会话时，目标必须使用任务保存的 threadBinding.threadId 和 threadBinding.codexHos`
  - 新：`"使用 Codex wait_threads 等待遠端會話時，目標必須使用任務儲存的 threadBinding.threadId 和 threadBinding.codexHos`
- shared/taskboard-automation.mjs:125
  - 舊：`"执行完成并验证后，先用 comment add 记录关键改动、验证结果、执行结果和剩余风险，再使用 ownedVersion、显式 --if-version 和认领时保存的完整 `
  - 新：`"執行完成並驗證後，先用 comment add 記錄關鍵改動、驗證結果、執行結果和剩餘風險，再使用 ownedVersion、顯式 --if-version 和認領時儲存的完整 `

### 194. `标题区` → `標題區`（2 次）

- web/src/components/GanttView.tsx:510
  - 舊：`: text("收起标题区域", "Collapse title area")}`
  - 新：`: text("收起標題區域", "Collapse title area")}`
- web/src/components/GanttView.tsx:514
  - 舊：`: text("收起标题区域", "Collapse title area")}`
  - 新：`: text("收起標題區域", "Collapse title area")}`

### 195. `测` → `測`（2 次）

- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `

### 196. `添加标签` → `新增標籤`（2 次）

- web/src/components/LabelPicker.tsx:152
  - 舊：`placeholder={text("添加标签…", "Add labels…")}`
  - 新：`placeholder={text("新增標籤…", "Add labels…")}`
- web/src/components/TaskDetail.tsx:1809
  - 舊：`placeholder={text("添加标签…", "Add labels…")}`
  - 新：`placeholder={text("新增標籤…", "Add labels…")}`

### 197. `添加筛选` → `新增篩選`（2 次）

- web/src/components/TaskFilterMenu.tsx:481
  - 舊：`<span className="sr-only">{text("添加筛选", "Add filter")}</span>`
  - 新：`<span className="sr-only">{text("新增篩選", "Add filter")}</span>`
- web/src/components/TaskFilterMenu.tsx:489
  - 舊：`placeholder={text("添加筛选…", "Add filter…")}`
  - 新：`placeholder={text("新增篩選…", "Add filter…")}`

### 198. `添加评论` → `新增評論`（2 次）

- web/src/components/TaskDetail.tsx:1492
  - 舊：`aria-label={text("添加评论附件", "Add comment attachments")}`
  - 新：`aria-label={text("新增評論附件", "Add comment attachments")}`
- web/src/components/TaskDetail.tsx:1614
  - 舊：`aria-label={text("添加评论附件", "Add comment attachments")}`
  - 新：`aria-label={text("新增評論附件", "Add comment attachments")}`

### 199. `添加说` → `新增說`（2 次）

- web/src/components/ProjectReadmeView.tsx:215
  - 舊：`placeholder={text("添加说明...", "Add notes...")}`
  - 新：`placeholder={text("新增說明...", "Add notes...")}`
- web/src/components/ProjectReadmeView.tsx:252
  - 舊：`: text("添加说明...", "Add notes...")}`
  - 新：`: text("新增說明...", "Add notes...")}`

### 200. `源码` → `原始碼`（2 次）

- web/src/components/MarkdownDocument.tsx:386
  - 舊：`"无法渲染 Mermaid 图，下面显示图表源码。",`
  - 新：`"無法渲染 Mermaid 圖，下面顯示圖表原始碼。",`
- web/src/components/MarkdownDocument.tsx:390
  - 舊：`<summary>{text("Mermaid 源码", "Mermaid source")}</summary>`
  - 新：`<summary>{text("Mermaid 原始碼", "Mermaid source")}</summary>`

### 201. `状态写` → `狀態寫`（2 次）

- shared/taskboard-automation.mjs:109
  - 舊：`"先检查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
  - 新：`"先檢查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`

### 202. `目录` → `錄`（2 次）

- shared/taskboard-automation.mjs:128
  - 舊：``[$manage-taskboard](${request.skillPath}) e-taskboard 每 ${request.intervalMinutes} 分钟检查任务`
  - 新：``[$manage-taskboard](${request.skillPath}) e-taskboard 每 ${request.intervalMinutes} 分鐘檢查任務`
- web/src/App.tsx:1091
  - 舊：`"请先在 Codex 中添加并映射该项目目录",`
  - 新：`"請先在 Codex 中新增並對映該專案目錄",`

### 203. `目录对应` → `錄對應`（2 次）

- web/src/App.tsx:3769
  - 舊：`"让 Codex 检查当前项目目录对应的对话，并整理任务状态。",`
  - 新：`"讓 Codex 檢查當前專案目錄對應的對話，並整理任務狀態。",`
- web/src/App.tsx:3782
  - 舊：`"只检查当前项目目录对应的 Codex 对话。请将其中已完成、处理中和待执行的任务整理并导入当前项目的 Taskboard。",`
  - 新：`"只檢查當前專案目錄對應的 Codex 對話。請將其中已完成、處理中和待執行的任務整理並匯入當前專案的 Taskboard。",`

### 204. `确远程项目` → `確遠端專案對`（2 次）

- shared/taskboard-automation.mjs:107
  - 舊：``本自动化仅在本机作为任务面板控制器运行；实际开发必须派发到 Codex SSH 远程项目。导入项目的基础 identity 是 projectId=${JSON.stringif`
  - 新：``本自動化僅在本機作為任務面板控制器執行；實際開發必須派發到 Codex SSH 遠端專案。匯入專案的基礎 identity 是 projectId=${JSON.stringif`
- shared/taskboard-automation.mjs:110
  - 舊：``未绑定议题必须先从上述精确远程项目映射解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
  - 新：``未繫結議題必須先從上述精確遠端專案對映解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`

### 205. `索` → `尋`（2 次）

- web/src/App.tsx:3640
  - 舊：`aria-label={text("清除搜索", "Clear search")}`
  - 新：`aria-label={text("清除搜尋", "Clear search")}`
- web/src/components/OtherTasksPanel.tsx:342
  - 舊：`? text("搜索和筛选会同步作用于所有状态。", "Search and filters apply to every status.")`
  - 新：`? text("搜尋和篩選會同步作用於所有狀態。", "Search and filters apply to every status.")`

### 206. `索资` → `尋資`（2 次）

- web/src/components/AiChat.tsx:810
  - 舊：`web: ["搜索资料", "Search the web"],`
  - 新：`web: ["搜尋資料", "Search the web"],`
- web/src/components/AiChat.tsx:811
  - 舊：`web_search: ["搜索资料", "Search the web"],`
  - 新：`web_search: ["搜尋資料", "Search the web"],`

### 207. `级` → `級`（2 次）

- server/jira-integration.mjs:399
  - 舊：`"请先使用原 Jira 地址完成配置升级，再修改地址",`
  - 新：`"請先使用原 Jira 地址完成配置升級，再修改地址",`
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `

### 208. `级为` → `級為`（2 次）

- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `
- shared/taskboard-automation.mjs:125
  - 舊：`"执行完成并验证后，先用 comment add 记录关键改动、验证结果、执行结果和剩余风险，再使用 ownedVersion、显式 --if-version 和认领时保存的完整 `
  - 新：`"執行完成並驗證後，先用 comment add 記錄關鍵改動、驗證結果、執行結果和剩餘風險，再使用 ownedVersion、顯式 --if-version 和認領時儲存的完整 `

### 209. `终态` → `終態`（2 次）

- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `

### 210. `给` → `給`（2 次）

- server/app.mjs:2505
  - 舊：`"请在 Jira 中新建议题，Taskboard 当前只同步已分配给你的任务",`
  - 新：`"請在 Jira 中新建議題，Taskboard 當前只同步已分配給你的任務",`
- web/src/components/AiChat.tsx:2990
  - 舊：`aria-label={text("发送给 Codex 的消息", "Message to Codex")}`
  - 新：`aria-label={text("傳送給 Codex 的訊息", "Message to Codex")}`

### 211. `编辑议题` → `編輯議題`（2 次）

- web/src/components/TaskContextMenu.tsx:369
  - 舊：`label={text("编辑议题", "Edit issue")}`
  - 新：`label={text("編輯議題", "Edit issue")}`
- web/src/components/TaskDetail.tsx:1187
  - 舊：`aria-label={text("编辑议题描述", "Edit issue description")}`
  - 新：`aria-label={text("編輯議題描述", "Edit issue description")}`

### 212. `计进` → `計進`（2 次）

- web/src/components/DashboardView.tsx:341
  - 舊：`<span>{text("累计进度", "Cumulative progress")}</span>`
  - 新：`<span>{text("累計進度", "Cumulative progress")}</span>`
- web/src/components/DashboardView.tsx:355
  - 舊：``项目累计进度：范围 ${progressData.scope}，已开始 ${progressData.started}，已完成 ${progressData.completed}`
  - 新：``專案累計進度：範圍 ${progressData.scope}，已開始 ${progressData.started}，已完成 ${progressData.completed}`

### 213. `议题内` → `議題內`（2 次）

- shared/taskboard-automation.mjs:102
  - 舊：`"每次仅处理一个符合依赖条件的 todo：选定后先用 issue get 读取最新议题内容，并用 comment list 读取全部评论。根据描述和最新评论判断是否允许开始；若其中`
  - 新：`"每次僅處理一個符合依賴條件的 todo：選定後先用 issue get 讀取最新議題內容，並用 comment list 讀取全部評論。根據描述和最新評論判斷是否允許開始；若其中`
- web/src/components/TaskDetail.tsx:1073
  - 舊：`<article className="issue-editor" aria-label={text("议题内容", "Issue content")}>`
  - 新：`<article className="issue-editor" aria-label={text("議題內容", "Issue content")}>`

### 214. `访问` → `訪問`（2 次）

- web/src/components/AiChat.tsx:3347
  - 舊：`<strong id="ai-chat-confirm-title">{text("允许完全访问？", "Allow full access?")}</strong>`
  - 新：`<strong id="ai-chat-confirm-title">{text("允許完全訪問？", "Allow full access?")}</strong>`
- web/src/components/AiChat.tsx:3349
  - 舊：`"本次消息允许 Codex 访问工作区之外的文件和命令。确认只对本次发送生效。",`
  - 新：`"本次訊息允許 Codex 訪問工作區之外的檔案和命令。確認只對本次傳送生效。",`

### 215. `评论对话` → `評論對話`（2 次）

- web/src/components/TaskConversationMenu.tsx:21
  - 舊：`? text("评论对话 · 复制恢复命令", "Comment conversation · Copy resume command")`
  - 新：`? text("評論對話 · 複製恢復命令", "Comment conversation · Copy resume command")`
- web/src/components/TaskConversationMenu.tsx:25
  - 舊：`? text("评论对话", "Comment conversation")`
  - 新：`? text("評論對話", "Comment conversation")`

### 216. `请刷` → `請重`（2 次）

- web/src/components/ProjectReadmeView.tsx:129
  - 舊：`"项目文档已被其他协作者或 Agent 更新，请刷新后重试。",`
  - 新：`"專案文件已被其他協作者或 Agent 更新，請重新整理後重試。",`
- web/src/components/TaskDetail.tsx:152
  - 舊：`"该议题已在其他位置更新，请刷新后重试。",`
  - 新：`"該議題已在其他位置更新，請重新整理後重試。",`

### 217. `请检` → `請檢`（2 次）

- server/jira-integration.mjs:184
  - 舊：`timedOut ? "连接 Jira 超时" : "无法连接 Jira，请检查地址和内网连接",`
  - 新：`timedOut ? "連線 Jira 超時" : "無法連線 Jira，請檢查地址和內網連線",`
- server/jira-integration.mjs:193
  - 舊：`"Jira 登录失败，请检查用户名、密码、Basic Auth 或 CAPTCHA 状态",`
  - 新：`"Jira 登入失敗，請檢查使用者名稱、密碼、Basic Auth 或 CAPTCHA 狀態",`

### 218. `赖条` → `賴條`（2 次）

- shared/taskboard-automation.mjs:102
  - 舊：`"每次仅处理一个符合依赖条件的 todo：选定后先用 issue get 读取最新议题内容，并用 comment list 读取全部评论。根据描述和最新评论判断是否允许开始；若其中`
  - 新：`"每次僅處理一個符合依賴條件的 todo：選定後先用 issue get 讀取最新議題內容，並用 comment list 讀取全部評論。根據描述和最新評論判斷是否允許開始；若其中`
- shared/taskboard-automation.mjs:103
  - 舊：`"完成 issue get 和 comment list 后、移动状态前，必须再次运行 issue get，并复核 relations.blockedBy 仍为空或其中每个依赖的 `
  - 新：`"完成 issue get 和 comment list 後、移動狀態前，必須再次執行 issue get，並複核 relations.blockedBy 仍為空或其中每個依賴的 `

### 219. `跃` → `躍`（2 次）

- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `

### 220. `载` → `載`（2 次）

- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`
- shared/taskboard-automation.mjs:121
  - 舊：``确认允许开始后，只有 threadId 和 threadBinding 都为空且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前认领。认领必须使用刚读取的 ve`
  - 新：``確認允許開始後，只有 threadId 和 threadBinding 都為空且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前認領。認領必須使用剛讀取的 v`

### 221. `输` → `輸`（2 次）

- server/jira-integration.mjs:413
  - 舊：`"修改 Jira 地址或用户名时必须重新输入密码",`
  - 新：`"修改 Jira 地址或使用者名稱時必須重新輸入密碼",`
- server/project-summary.mjs:42
  - 舊：`"要求：只输出一段 60 至 120 字的简体中文；直接说明当前进展、主要风险或阻碍、下一步重点；不要使用标题、列表或 Markdown；不要调用工具。",`
  - 新：`"要求：只輸出一段 60 至 120 字的簡體中文；直接說明當前進展、主要風險或阻礙、下一步重點；不要使用標題、列表或 Markdown；不要呼叫工具。",`

### 222. `达` → `達`（2 次）

- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `

### 223. `过该议题` → `過該議題`（2 次）

- shared/taskboard-automation.mjs:112
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、绑定身份未变化、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、繫結身份未變化、未歸檔且描述和最新評論未變化時，用最`
- shared/taskboard-automation.mjs:122
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、未绑定其他会话、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、未繫結其他會話、未歸檔且描述和最新評論未變化時，用最`

### 224. `选择对话` → `選擇對話`（2 次）

- web/src/components/AiChat.tsx:2790
  - 舊：`"选择对话或从当前项目新建",`
  - 新：`"選擇對話或從當前專案新建",`
- web/src/components/TaskConversationMenu.tsx:140
  - 舊：`aria-label={text("选择对话", "Select conversation")}`
  - 新：`aria-label={text("選擇對話", "Select conversation")}`

### 225. `销` → `銷`（2 次）

- web/src/App.tsx:4150
  - 舊：``“${pendingArchivedTaskDelete.title}”及其评论和附件将被永久删除，此操作无法撤销。`,`
  - 新：``“${pendingArchivedTaskDelete.title}”及其評論和附件將被永久刪除，此操作無法撤銷。`,`
- web/src/components/TaskDetail.tsx:1943
  - 舊：`<p>{text("此操作无法撤销。", "This action cannot be undone.")}</p>`
  - 新：`<p>{text("此操作無法撤銷。", "This action cannot be undone.")}</p>`

### 226. `间` → `間`（2 次）

- web/src/components/ProjectAutomationMenu.tsx:232
  - 舊：`<span>{text("间隔", "Interval")}</span>`
  - 新：`<span>{text("間隔", "Interval")}</span>`
- web/src/components/ProjectAutomationMenu.tsx:244
  - 舊：`ariaLabel={text("间隔", "Interval")}`
  - 新：`ariaLabel={text("間隔", "Interval")}`

### 227. `陈旧发` → `陳舊發`（2 次）

- shared/taskboard-automation.mjs:112
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、绑定身份未变化、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、繫結身份未變化、未歸檔且描述和最新評論未變化時，用最`
- shared/taskboard-automation.mjs:122
  - 舊：`"若因 version 陈旧发生版本冲突，重新运行 issue get 和 comment list；仅当仍为可认领 todo、未绑定其他会话、未归档且描述和最新评论未变化时，用最`
  - 新：`"若因 version 陳舊發生版本衝突，重新執行 issue get 和 comment list；僅當仍為可認領 todo、未繫結其他會話、未歸檔且描述和最新評論未變化時，用最`

### 228. `随后结` → `隨後結`（2 次）

- shared/taskboard-automation.mjs:110
  - 舊：``未绑定议题必须先从上述精确远程项目映射解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
  - 新：``未繫結議題必須先從上述精確遠端專案對映解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `

### 229. `隐` → `隱`（2 次）

- web/src/App.tsx:3655
  - 舊：`<span>{text("隐藏已完成", "Hide completed")}</span>`
  - 新：`<span>{text("隱藏已完成", "Hide completed")}</span>`
- web/src/components/BoardCardDisplayMenu.tsx:266
  - 舊：`["hidden", text("隐藏", "Hidden")],`
  - 新：`["hidden", text("隱藏", "Hidden")],`

### 230. `项目` → `立專案`（2 次）

- web/src/App.tsx:3530
  - 舊：`<span>{text("创建项目", "Create project")}</span>`
  - 新：`<span>{text("建立專案", "Create project")}</span>`
- web/src/App.tsx:4022
  - 舊：`<h2 id="project-create-title">{text("创建项目", "Create project")}</h2>`
  - 新：`<h2 id="project-create-title">{text("建立專案", "Create project")}</h2>`

### 231. `验证结` → `驗證結`（2 次）

- shared/taskboard-automation.mjs:117
  - 舊：`"使用 Codex wait_threads 等待远程会话时，目标必须使用任务保存的 threadBinding.threadId 和 threadBinding.codexHos`
  - 新：`"使用 Codex wait_threads 等待遠端會話時，目標必須使用任務儲存的 threadBinding.threadId 和 threadBinding.codexHos`
- shared/taskboard-automation.mjs:125
  - 舊：`"执行完成并验证后，先用 comment add 记录关键改动、验证结果、执行结果和剩余风险，再使用 ownedVersion、显式 --if-version 和认领时保存的完整 `
  - 新：`"執行完成並驗證後，先用 comment add 記錄關鍵改動、驗證結果、執行結果和剩餘風險，再使用 ownedVersion、顯式 --if-version 和認領時儲存的完整 `

### 232. `默认` → `預設`（2 次）

- web/src/components/TaskFilterMenu.tsx:208
  - 舊：`{ value: "default", label: text("默认排序", "Default order") },`
  - 新：`{ value: "default", label: text("預設排序", "Default order") },`
- web/src/components/TaskFilterMenu.tsx:250
  - 舊：`keywords: "sort order name priority 默认 名称 优先级",`
  - 新：`keywords: "sort order name priority 預設 名稱 優先順序",`

### 233. `与保` → `與儲`（1 次）

- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`

### 234. `个历` → `個歷`（1 次）

- web/src/components/AiChat.tsx:2919
  - 舊：`: text("打开一个历史对话", "Open a chat from history")}</strong>`
  - 新：`: text("開啟一個歷史對話", "Open a chat from history")}</strong>`

### 235. `个实` → `個`（1 次）

- server/jira-integration.mjs:267
  - 舊：`"当前 Jira 地址指向了另一个实例，请重新连接后再操作",`
  - 新：`"當前 Jira 地址指向了另一個例項，請重新連線後再操作",`

### 236. `个文件` → `個檔案`（1 次）

- web/src/components/AiChat.tsx:1057
  - 舊：``${detail.value.length} 个文件`,`
  - 新：``${detail.value.length} 個檔案`,`

### 237. `个条` → `個條`（1 次）

- web/src/components/TaskFilterMenu.tsx:563
  - 舊：`? text(`筛选议题，已启用 ${activeCount} 个条件`, `Filter issues, ${activeCount} active`)`
  - 新：`? text(`篩選議題，已啟用 ${activeCount} 個條件`, `Filter issues, ${activeCount} active`)`

### 238. `个筛选条` → `個篩選條`（1 次）

- web/src/components/TaskFilterMenu.tsx:568
  - 舊：`? text(`已启用 ${activeCount} 个筛选条件 (F)`, `${activeCount} active filters (F)`)`
  - 新：`? text(`已啟用 ${activeCount} 個篩選條件 (F)`, `${activeCount} active filters (F)`)`

### 239. `个简` → `個簡`（1 次）

- web/src/components/TaskEditor.tsx:358
  - 舊：`"请为议题填写一个简短、明确的标题。",`
  - 新：`"請為議題填寫一個簡短、明確的標題。",`

### 240. `个顶层议题` → `個頂層議題`（1 次）

- web/src/components/DashboardView.tsx:761
  - 舊：`? `${projectCompletion.completedParents}/${projectCompletion.parentCount} 个顶层议题完成 · ${comp`
  - 新：`? `${projectCompletion.completedParents}/${projectCompletion.parentCount} 個頂層議題完成 · ${comp`

### 241. `为项目负责` → `為專案負責`（1 次）

- server/project-summary.mjs:41
  - 舊：`"你是 Codex。请根据下面的任务面板快照，为项目负责人写一段项目总结。",`
  - 新：`"你是 Codex。請根據下面的任務面板快照，為專案負責人寫一段專案總結。",`

### 242. `为默认` → `為預設`（1 次）

- web/src/components/BoardCardDisplayMenu.tsx:337
  - 舊：`{text("重置为默认", "Reset to default")}`
  - 新：`{text("重置為預設", "Reset to default")}`

### 243. `义` → `義`（1 次）

- web/src/components/TaskEditor.tsx:719
  - 舊：`<label className="custom-date-row"><span>{text("自定义…", "Custom…")}</span><input type="date`
  - 新：`<label className="custom-date-row"><span>{text("自定義…", "Custom…")}</span><input type="date`

### 244. `了` → `瞭`（1 次）

- web/src/components/AiChat.tsx:3177
  - 舊：`{text("了解更多", "Learn more")}`
  - 新：`{text("瞭解更多", "Learn more")}`

### 245. `云` → `雲`（1 次）

- server/app.mjs:2012
  - 舊：`"Jira 连接当前仅支持本地数据模式，请先退出云端协作模式",`
  - 新：`"Jira 連線當前僅支援本地資料模式，請先退出雲端協作模式",`

### 246. `互联网时` → `網際網路時`（1 次）

- web/src/components/AiChat.tsx:255
  - 舊：`"read-only": ["编辑外部文件和使用互联网时始终询问", "Always ask before editing external files or using the `
  - 新：`"read-only": ["編輯外部檔案和使用網際網路時始終詢問", "Always ask before editing external files or using the`

### 247. `仅处` → `僅處`（1 次）

- shared/taskboard-automation.mjs:102
  - 舊：`"每次仅处理一个符合依赖条件的 todo：选定后先用 issue get 读取最新议题内容，并用 comment list 读取全部评论。根据描述和最新评论判断是否允许开始；若其中`
  - 新：`"每次僅處理一個符合依賴條件的 todo：選定後先用 issue get 讀取最新議題內容，並用 comment list 讀取全部評論。根據描述和最新評論判斷是否允許開始；若其中`

### 248. `仅对检测` → `僅對檢測`（1 次）

- web/src/components/AiChat.tsx:256
  - 舊：`"workspace-write": ["仅对检测到的风险操作请求批准", "Ask only for operations that are detected as risky"`
  - 新：`"workspace-write": ["僅對檢測到的風險操作請求批准", "Ask only for operations that are detected as risky"`

### 249. `从当` → `從當`（1 次）

- web/src/components/AiChat.tsx:2790
  - 舊：`"选择对话或从当前项目新建",`
  - 新：`"選擇對話或從當前專案新建",`

### 250. `仪` → `儀`（1 次）

- web/src/App.tsx:3587
  - 舊：`{text("仪表盘", "Dashboard")}`
  - 新：`{text("儀表盤", "Dashboard")}`

### 251. `们` → `們`（1 次）

- shared/taskboard-automation.mjs:101
  - 舊：`"跳过带 ssh-import 标签的议题：它们是历史 SSH 会话的导入记录，不是新工作，认领会重复启动旧会话。所有 todo 都带该标签时本轮直接结束，不改状态、不暂停自动化。`
  - 新：`"跳過帶 ssh-import 標籤的議題：它們是歷史 SSH 會話的匯入記錄，不是新工作，認領會重複啟動舊會話。所有 todo 都帶該標籤時本輪直接結束，不改狀態、不暫停自動化。`

### 252. `会话处` → `會話處`（1 次）

- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `

### 253. `会话绑定` → `會話繫結`（1 次）

- shared/taskboard-automation.mjs:121
  - 舊：``确认允许开始后，只有 threadId 和 threadBinding 都为空且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前认领。认领必须使用刚读取的 ve`
  - 新：``確認允許開始後，只有 threadId 和 threadBinding 都為空且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前認領。認領必須使用剛讀取的 v`

### 254. `会话认领` → `會話認領`（1 次）

- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `

### 255. `传旧` → `傳舊`（1 次）

- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `

### 256. `传输账号` → `傳輸賬號`（1 次）

- web/src/components/JiraConnectionDialog.tsx:87
  - 舊：`"HTTP 会在内网中以可读取形式传输账号密码。",`
  - 新：`"HTTP 會在內網中以可讀取形式傳輸賬號密碼。",`

### 257. `体` → `體`（1 次）

- web/src/App.tsx:2528
  - 舊：`...(postCreateWriteFailed ? [{ zh: "正文或媒体", en: "description or media" }] : []),`
  - 新：`...(postCreateWriteFailed ? [{ zh: "正文或媒體", en: "description or media" }] : []),`

### 258. `侧边栏` → `側邊欄`（1 次）

- web/src/App.tsx:3405
  - 舊：`aria-label={text("展开 Codex 侧边栏", "Expand Codex sidebar")}`
  - 新：`aria-label={text("展開 Codex 側邊欄", "Expand Codex sidebar")}`

### 259. `侧边栏显` → `側邊欄顯`（1 次）

- web/src/components/BoardCardDisplayMenu.tsx:265
  - 舊：`["sidebar", text("侧边栏显示", "Sidebar")],`
  - 新：`["sidebar", text("側邊欄顯示", "Sidebar")],`

### 260. `关联` → `關聯`（1 次）

- web/src/components/TaskEditor.tsx:659
  - 舊：`: text("关联", "Related");`
  - 新：`: text("關聯", "Related");`

### 261. `关联对话` → `關聯對話`（1 次）

- web/src/components/TaskConversationMenu.tsx:148
  - 舊：`<div className="task-conversation-menu-heading">{text("关联对话", "Linked conversations")}</di`
  - 新：`<div className="task-conversation-menu-heading">{text("關聯對話", "Linked conversations")}</di`

### 262. `关闭显` → `關閉顯`（1 次）

- web/src/components/BoardCardDisplayMenu.tsx:255
  - 舊：`aria-label={text("关闭显示设置", "Close display settings")}`
  - 新：`aria-label={text("關閉顯示設定", "Close display settings")}`

### 263. `关闭编辑` → `關閉編輯`（1 次）

- web/src/components/TaskEditor.tsx:495
  - 舊：`aria-label={text("关闭编辑器", "Close editor")}`
  - 新：`aria-label={text("關閉編輯器", "Close editor")}`

### 264. `内` → `內`（1 次）

- web/src/App.tsx:2533
  - 舊：``${saved.identifier} 已创建，但以下内容写入失败：${failedWrites.map((failure) => failure.zh).join("、")}。`
  - 新：``${saved.identifier} 已建立，但以下內容寫入失敗：${failedWrites.map((failure) => failure.zh).join("、")}。`

### 265. `内网` → `內網`（1 次）

- web/src/components/JiraConnectionDialog.tsx:87
  - 舊：`"HTTP 会在内网中以可读取形式传输账号密码。",`
  - 新：`"HTTP 會在內網中以可讀取形式傳輸賬號密碼。",`

### 266. `内网连接` → `內網連線`（1 次）

- server/jira-integration.mjs:184
  - 舊：`timedOut ? "连接 Jira 超时" : "无法连接 Jira，请检查地址和内网连接",`
  - 新：`timedOut ? "連線 Jira 超時" : "無法連線 Jira，請檢查地址和內網連線",`

### 267. `内置` → `內建`（1 次）

- web/src/components/TaskConversationMenu.tsx:18
  - 舊：`if (conversation.kind === "local-ai") return text("内置 AI", "Built-in AI");`
  - 新：`if (conversation.kind === "local-ai") return text("內建 AI", "Built-in AI");`

### 268. `刷` → `重`（1 次）

- integrations/deepseek-harness/client.js:98
  - 舊：`"刷新",`
  - 新：`"重新整理",`

### 269. `前缀` → `字首`（1 次）

- shared/taskboard-automation.mjs:129
  - 舊：``本轮所有 taskctl 操作都使用完整命令前缀 ${taskctlCommand}，不要使用 PATH 中的 taskctl。`,`
  - 新：``本輪所有 taskctl 操作都使用完整命令字首 ${taskctlCommand}，不要使用 PATH 中的 taskctl。`,`

### 270. `办设置` → `辦設定`（1 次）

- web/src/components/ProjectAutomationMenu.tsx:165
  - 舊：`aria-label={text("自动认领待办设置", "Auto-claim settings")}`
  - 新：`aria-label={text("自動認領待辦設定", "Auto-claim settings")}`

### 271. `加载` → `載入`（1 次）

- web/src/components/TaskDetail.tsx:1318
  - 舊：`<div className="comments-loading" aria-label={text("正在加载活动", "Loading activity")} aria-bus`
  - 新：`<div className="comments-loading" aria-label={text("正在載入活動", "Loading activity")} aria-bus`

### 272. `加载议题` → `載入議題`（1 次）

- web/src/App.tsx:3860
  - 舊：`<div className="loading-board" aria-label={text("正在加载议题", "Loading issues")} aria-busy="tr`
  - 新：`<div className="loading-board" aria-label={text("正在載入議題", "Loading issues")} aria-busy="tr`

### 273. `加载议题时` → `載入議題時`（1 次）

- web/src/App.tsx:882
  - 舊：`"加载议题时出现问题。",`
  - 新：`"載入議題時出現問題。",`

### 274. `加载项目` → `載入專案`（1 次）

- web/src/components/ProjectReadmeView.tsx:146
  - 舊：`<p>{text("正在加载项目文档…", "Loading Project Docs…")}</p>`
  - 新：`<p>{text("正在載入專案文件…", "Loading Project Docs…")}</p>`

### 275. `务保` → `務儲`（1 次）

- shared/taskboard-automation.mjs:117
  - 舊：`"使用 Codex wait_threads 等待远程会话时，目标必须使用任务保存的 threadBinding.threadId 和 threadBinding.codexHos`
  - 新：`"使用 Codex wait_threads 等待遠端會話時，目標必須使用任務儲存的 threadBinding.threadId 和 threadBinding.codexHos`

### 276. `务条` → `務條`（1 次）

- web/src/components/ProjectAutomationMenu.tsx:92
  - 舊：`? text("等待任务条件", "Waiting for task conditions")`
  - 新：`? text("等待任務條件", "Waiting for task conditions")`

### 277. `务绑定` → `務繫結`（1 次）

- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`

### 278. `务说` → `務說`（1 次）

- web/src/components/ProjectAutomationMenu.tsx:309
  - 舊：`"当前待办任务都需要等待，已暂停本轮自动认领。新增可执行任务，或更新任务说明、最新评论后，将自动重新判断。",`
  - 新：`"當前待辦任務都需要等待，已暫停本輪自動認領。新增可執行任務，或更新任務說明、最新評論後，將自動重新判斷。",`

### 279. `动归档` → `動歸檔`（1 次）

- server/app.mjs:3004
  - 舊：`throw new ApiError(409, "JIRA_ARCHIVE_UNAVAILABLE", "Jira 任务由同步范围自动管理，不能手动归档");`
  - 新：`throw new ApiError(409, "JIRA_ARCHIVE_UNAVAILABLE", "Jira 任務由同步範圍自動管理，不能手動歸檔");`

### 280. `动状态` → `動狀態`（1 次）

- shared/taskboard-automation.mjs:103
  - 舊：`"完成 issue get 和 comment list 后、移动状态前，必须再次运行 issue get，并复核 relations.blockedBy 仍为空或其中每个依赖的 `
  - 新：`"完成 issue get 和 comment list 後、移動狀態前，必須再次執行 issue get，並複核 relations.blockedBy 仍為空或其中每個依賴的 `

### 281. `动认领开关` → `動認領開關`（1 次）

- web/src/components/ProjectAutomationMenu.tsx:175
  - 舊：`<span>{text("自动认领开关", "Auto-claim")}</span>`
  - 新：`<span>{text("自動認領開關", "Auto-claim")}</span>`

### 282. `动读` → `動讀`（1 次）

- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`

### 283. `区` → `區`（1 次）

- web/src/components/AiChat.tsx:3349
  - 舊：`"本次消息允许 Codex 访问工作区之外的文件和命令。确认只对本次发送生效。",`
  - 新：`"本次訊息允許 Codex 訪問工作區之外的檔案和命令。確認只對本次傳送生效。",`

### 284. `参与` → `參與`（1 次）

- web/src/components/TaskCard.tsx:248
  - 舊：``参与人：${participants.map((participant) => participant.name).join("、")}`,`
  - 新：``參與人：${participants.map((participant) => participant.name).join("、")}`,`

### 285. `参数保` → `引數儲`（1 次）

- shared/taskboard-automation.mjs:116
  - 舊：`"新建远程任务成功后，使用 ownedVersion 和显式 --if-version 再次移动到 in_progress；必须用完整 binding 参数保存 create_th`
  - 新：`"新建遠端任務成功後，使用 ownedVersion 和顯式 --if-version 再次移動到 in_progress；必須用完整 binding 引數儲存 create_th`

### 286. `发布` → `釋出`（1 次）

- web/src/components/TaskDetail.tsx:1656
  - 舊：`{submitting ? text("发布中…", "Posting…") : text("评论", "Comment")}`
  - 新：`{submitting ? text("釋出中…", "Posting…") : text("評論", "Comment")}`

### 287. `变状态为` → `變狀態為`（1 次）

- web/src/components/TaskDetail.tsx:1635
  - 舊：`<span>{text("改变状态为-等待认领", "Change status to Todo")}</span>`
  - 新：`<span>{text("改變狀態為-等待認領", "Change status to Todo")}</span>`

### 288. `只` → `隻`（1 次）

- shared/taskboard-automation.mjs:109
  - 舊：`"先检查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
  - 新：`"先檢查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`

### 289. `号` → `號`（1 次）

- server/jira-config.mjs:53
  - 舊：`"Jira 用户名不能为空、不能包含冒号，且不能超过 254 个字符",`
  - 新：`"Jira 使用者名稱不能為空、不能包含冒號，且不能超過 254 個字元",`

### 290. `后无` → `後無`（1 次）

- web/src/App.tsx:4080
  - 舊：`"仅空项目可以删除。删除后无法恢复。",`
  - 新：`"僅空專案可以刪除。刪除後無法恢復。",`

### 291. `后继续执` → `後繼續執`（1 次）

- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`

### 292. `后续创` → `後續`（1 次）

- shared/taskboard-automation.mjs:132
  - 舊：``本次处理或交接后，再次运行 ${taskctlCommand} issue list --project ${request.taskboardProjectId} --stat`
  - 新：``本次處理或交接後，再次執行 ${taskctlCommand} issue list --project ${request.taskboardProjectId} --stat`

### 293. `后让` → `後讓`（1 次）

- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`

### 294. `后记录响应` → `後記錄響應`（1 次）

- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`

### 295. `周` → `週`（1 次）

- web/src/components/TaskDetail.tsx:1887
  - 舊：`{ value: "week", label: text("每周", "Weekly"), icon: <RecurrenceIcon color="currentColor" s`
  - 新：`{ value: "week", label: text("每週", "Weekly"), icon: <RecurrenceIcon color="currentColor" s`

### 296. `周后` → `週後`（1 次）

- web/src/components/TaskEditor.tsx:722
  - 舊：`<button type="button" onClick={() => chooseDueDate(dateFromNow(7))}><strong>{text("一周后", "`
  - 新：`<button type="button" onClick={() => chooseDueDate(dateFromNow(7))}><strong>{text("一週後", "`

### 297. `周结` → `週結`（1 次）

- web/src/components/TaskEditor.tsx:721
  - 舊：`<button type="button" onClick={() => chooseDueDate(endOfWeek())}><strong>{text("本周结束", "En`
  - 新：`<button type="button" onClick={() => chooseDueDate(endOfWeek())}><strong>{text("本週結束", "En`

### 298. `响应丢` → `響應丟`（1 次）

- shared/taskboard-automation.mjs:116
  - 舊：`"新建远程任务成功后，使用 ownedVersion 和显式 --if-version 再次移动到 in_progress；必须用完整 binding 参数保存 create_th`
  - 新：`"新建遠端任務成功後，使用 ownedVersion 和顯式 --if-version 再次移動到 in_progress；必須用完整 binding 引數儲存 create_th`

### 299. `复制文件` → `複製檔案`（1 次）

- web/src/components/DescriptionDocument.tsx:83
  - 舊：`onCopy(localPath, text("已复制文件路径", "File path copied"));`
  - 新：`onCopy(localPath, text("已複製檔案路徑", "File path copied"));`

### 300. `复制标题` → `複製標題`（1 次）

- web/src/components/TaskContextMenu.tsx:401
  - 舊：`label={text("复制标题", "Copy title")}`
  - 新：`label={text("複製標題", "Copy title")}`

### 301. `复制终` → `複製終`（1 次）

- web/src/components/TaskDetail.tsx:390
  - 舊：`<span>{text("复制终端命令", "Copy terminal command")}</span>`
  - 新：`<span>{text("複製終端命令", "Copy terminal command")}</span>`

### 302. `复制链接` → `複製連結`（1 次）

- web/src/components/TaskDetail.tsx:1719
  - 舊：`<span className="detail-copy-action-label">{text("复制链接", "Copy link")}</span>`
  - 新：`<span className="detail-copy-action-label">{text("複製連結", "Copy link")}</span>`

### 303. `复启动旧会话` → `複啟動舊會話`（1 次）

- shared/taskboard-automation.mjs:101
  - 舊：`"跳过带 ssh-import 标签的议题：它们是历史 SSH 会话的导入记录，不是新工作，认领会重复启动旧会话。所有 todo 都带该标签时本轮直接结束，不改状态、不暂停自动化。`
  - 新：`"跳過帶 ssh-import 標籤的議題：它們是歷史 SSH 會話的匯入記錄，不是新工作，認領會重複啟動舊會話。所有 todo 都帶該標籤時本輪直接結束，不改狀態、不暫停自動化。`

### 304. `复对话` → `復對話`（1 次）

- web/src/components/AiChat.tsx:2880
  - 舊：`{text("正在恢复对话…", "Restoring chat…")}`
  - 新：`{text("正在恢復對話…", "Restoring chat…")}`

### 305. `复议题` → `複議題`（1 次）

- web/src/components/TaskEditor.tsx:366
  - 舊：`"重复议题需要先设置最早截止日期。",`
  - 新：`"重複議題需要先設定最早截止日期。",`

### 306. `复频` → `複頻`（1 次）

- web/src/components/TaskEditor.tsx:729
  - 舊：`<label><span>{text("重复频率", "Repeat frequency")}</span><span className="recurrence-controls`
  - 新：`<label><span>{text("重複頻率", "Repeat frequency")}</span><span className="recurrence-controls`

### 307. `实现` → `實現`（1 次）

- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`

### 308. `实际` → `實際`（1 次）

- web/src/App.tsx:1392
  - 舊：`"Codex 没有返回实际生效的自动化策略",`
  - 新：`"Codex 沒有返回實際生效的自動化策略",`

### 309. `实际开发` → `實際開發`（1 次）

- shared/taskboard-automation.mjs:107
  - 舊：``本自动化仅在本机作为任务面板控制器运行；实际开发必须派发到 Codex SSH 远程项目。导入项目的基础 identity 是 projectId=${JSON.stringif`
  - 新：``本自動化僅在本機作為任務面板控制器執行；實際開發必須派發到 Codex SSH 遠端專案。匯入專案的基礎 identity 是 projectId=${JSON.stringif`

### 310. `对` → `對`（1 次）

- web/src/components/AiChat.tsx:3349
  - 舊：`"本次消息允许 Codex 访问工作区之外的文件和命令。确认只对本次发送生效。",`
  - 新：`"本次訊息允許 Codex 訪問工作區之外的檔案和命令。確認只對本次傳送生效。",`

### 311. `对后` → `對後`（1 次）

- shared/taskboard-automation.mjs:116
  - 舊：`"新建远程任务成功后，使用 ownedVersion 和显式 --if-version 再次移动到 in_progress；必须用完整 binding 参数保存 create_th`
  - 新：`"新建遠端任務成功後，使用 ownedVersion 和顯式 --if-version 再次移動到 in_progress；必須用完整 binding 引數儲存 create_th`

### 312. `对话创` → `對話`（1 次）

- web/src/components/AiChat.tsx:2922
  - 舊：`"Codex 会在新对话创建时记住当前项目。",`
  - 新：`"Codex 會在新對話建立時記住當前專案。",`

### 313. `对话暂时` → `對話暫時`（1 次）

- web/src/components/AiChat.tsx:2934
  - 舊：`? text("AI 对话暂时不可用", "AI chat is temporarily unavailable.")`
  - 新：`? text("AI 對話暫時不可用", "AI chat is temporarily unavailable.")`

### 314. `对项变` → `對項變`（1 次）

- shared/taskboard-automation.mjs:116
  - 舊：`"新建远程任务成功后，使用 ownedVersion 和显式 --if-version 再次移动到 in_progress；必须用完整 binding 参数保存 create_th`
  - 新：`"新建遠端任務成功後，使用 ownedVersion 和顯式 --if-version 再次移動到 in_progress；必須用完整 binding 引數儲存 create_th`

### 315. `射该项` → `該專案`（1 次）

- web/src/App.tsx:1091
  - 舊：`"请先在 Codex 中添加并映射该项目目录",`
  - 新：`"請先在 Codex 中新增並對映該專案目錄",`

### 316. `将当` → `將當`（1 次）

- shared/taskboard-automation.mjs:115
  - 舊：`"仅当 send_message_to_thread 成功，或 create_thread 成功返回远程 threadId，才视为远程 worker 已确认。未绑定议题在 crea`
  - 新：`"僅當 send_message_to_thread 成功，或 create_thread 成功返回遠端 threadId，才視為遠端 worker 已確認。未繫結議題在 crea`

### 317. `布` → `佈`（1 次）

- web/src/components/DashboardView.tsx:989
  - 舊：`<header><span>{text("标签分布", "Label distribution")} {Math.min(12, labelCounts.length)}</spa`
  - 新：`<header><span>{text("標籤分佈", "Label distribution")} {Math.min(12, labelCounts.length)}</spa`

### 318. `带该标签时` → `帶該標籤時`（1 次）

- shared/taskboard-automation.mjs:101
  - 舊：`"跳过带 ssh-import 标签的议题：它们是历史 SSH 会话的导入记录，不是新工作，认领会重复启动旧会话。所有 todo 都带该标签时本轮直接结束，不改状态、不暂停自动化。`
  - 新：`"跳過帶 ssh-import 標籤的議題：它們是歷史 SSH 會話的匯入記錄，不是新工作，認領會重複啟動舊會話。所有 todo 都帶該標籤時本輪直接結束，不改狀態、不暫停自動化。`

### 319. `帮` → `幫`（1 次）

- web/src/components/AiChat.tsx:219
  - 舊：`"workspace-write": ["帮我批准", "Approve selected actions"],`
  - 新：`"workspace-write": ["幫我批准", "Approve selected actions"],`

### 320. `并` → `併`（1 次）

- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `

### 321. `并复` → `並複`（1 次）

- shared/taskboard-automation.mjs:103
  - 舊：`"完成 issue get 和 comment list 后、移动状态前，必须再次运行 issue get，并复核 relations.blockedBy 仍为空或其中每个依赖的 `
  - 新：`"完成 issue get 和 comment list 後、移動狀態前，必須再次執行 issue get，並複核 relations.blockedBy 仍為空或其中每個依賴的 `

### 322. `并导` → `並匯`（1 次）

- web/src/App.tsx:3782
  - 舊：`"只检查当前项目目录对应的 Codex 对话。请将其中已完成、处理中和待执行的任务整理并导入当前项目的 Taskboard。",`
  - 新：`"只檢查當前專案目錄對應的 Codex 對話。請將其中已完成、處理中和待執行的任務整理並匯入當前專案的 Taskboard。",`

### 323. `并记录` → `並記錄`（1 次）

- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`

### 324. `并记录响应` → `並記錄響應`（1 次）

- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`

### 325. `并说` → `並說`（1 次）

- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`

### 326. `并验证后` → `並驗證後`（1 次）

- shared/taskboard-automation.mjs:125
  - 舊：`"执行完成并验证后，先用 comment add 记录关键改动、验证结果、执行结果和剩余风险，再使用 ownedVersion、显式 --if-version 和认领时保存的完整 `
  - 新：`"執行完成並驗證後，先用 comment add 記錄關鍵改動、驗證結果、執行結果和剩餘風險，再使用 ownedVersion、顯式 --if-version 和認領時儲存的完整 `

### 327. `应` → `應`（1 次）

- web/src/components/AiChat.tsx:3171
  - 舊：`<span>{text("应如何批准 Codex 操作？", "How should Codex operations be approved?")}</span>`
  - 新：`<span>{text("應如何批准 Codex 操作？", "How should Codex operations be approved?")}</span>`

### 328. `应开` → `應開`（1 次）

- shared/taskboard-automation.mjs:102
  - 舊：`"每次仅处理一个符合依赖条件的 todo：选定后先用 issue get 读取最新议题内容，并用 comment list 读取全部评论。根据描述和最新评论判断是否允许开始；若其中`
  - 新：`"每次僅處理一個符合依賴條件的 todo：選定後先用 issue get 讀取最新議題內容，並用 comment list 讀取全部評論。根據描述和最新評論判斷是否允許開始；若其中`

### 329. `开侧边栏` → `開側邊欄`（1 次）

- web/src/App.tsx:3406
  - 舊：`title={text("展开侧边栏", "Expand sidebar")}`
  - 新：`title={text("展開側邊欄", "Expand sidebar")}`

### 330. `开编辑` → `開編輯`（1 次）

- web/src/components/TaskEditor.tsx:485
  - 舊：`: text("展开编辑器", "Expand editor")}`
  - 新：`: text("展開編輯器", "Expand editor")}`

### 331. `归档状态` → `歸檔狀態`（1 次）

- web/src/components/TaskDetail.tsx:237
  - 舊：`archivedAt: ["归档状态", "archive status"],`
  - 新：`archivedAt: ["歸檔狀態", "archive status"],`

### 332. `录` → `入`（1 次）

- server/jira-integration.mjs:193
  - 舊：`"Jira 登录失败，请检查用户名、密码、Basic Auth 或 CAPTCHA 状态",`
  - 新：`"Jira 登入失敗，請檢查使用者名稱、密碼、Basic Auth 或 CAPTCHA 狀態",`

### 333. `录` → `錄對`（1 次）

- web/src/App.tsx:3123
  - 舊：`"SSH 远程项目缺少精确工作目录映射。",`
  - 新：`"SSH 遠端專案缺少精確工作目錄對映。",`

### 334. `户` → `戶`（1 次）

- web/src/components/AiChat.tsx:3110
  - 舊：`{disabled && <em>{text("当前客户端未接入执行", "No client handler available")}</em>}`
  - 新：`{disabled && <em>{text("當前客戶端未接入執行", "No client handler available")}</em>}`

### 335. `户显` → `者顯`（1 次）

- server/jira-config.mjs:117
  - 舊：`throw new JiraConfigError("INVALID_JIRA_CONFIG", "Jira 配置缺少用户显示名称");`
  - 新：`throw new JiraConfigError("INVALID_JIRA_CONFIG", "Jira 配置缺少使用者顯示名稱");`

### 336. `户输` → `者輸`（1 次）

- shared/taskboard-automation.mjs:117
  - 舊：`"使用 Codex wait_threads 等待远程会话时，目标必须使用任务保存的 threadBinding.threadId 和 threadBinding.codexHos`
  - 新：`"使用 Codex wait_threads 等待遠端會話時，目標必須使用任務儲存的 threadBinding.threadId 和 threadBinding.codexHos`

### 337. `打开对话` → `開啟對話`（1 次）

- web/src/components/TaskConversationMenu.tsx:115
  - 舊：`: text(`打开对话 ${conversations[0].title}`, `Open conversation ${conversations[0].title}`)}`
  - 新：`: text(`開啟對話 ${conversations[0].title}`, `Open conversation ${conversations[0].title}`)}`

### 338. `找` → `詢`（1 次）

- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `

### 339. `持读` → `援讀`（1 次）

- web/src/components/ProjectAutomationMenu.tsx:220
  - 舊：`"API Key 模式不支持读取 Codex App 额度",`
  - 新：`"API Key 模式不支援讀取 Codex App 額度",`

### 340. `据额` → `據額`（1 次）

- web/src/components/ProjectAutomationMenu.tsx:191
  - 舊：`<span>{text("根据额度启用/关闭", "Use quota limits")}</span>`
  - 新：`<span>{text("根據額度啟用/關閉", "Use quota limits")}</span>`

### 341. `接口` → `介面`（1 次）

- server/app.mjs:2047
  - 舊：`throw new ApiError(400, "UNKNOWN_QUERY_PARAMETER", "Jira 同步接口不接受查询参数");`
  - 新：`throw new ApiError(400, "UNKNOWN_QUERY_PARAMETER", "Jira 同步介面不接受查詢引數");`

### 342. `数组` → `陣列`（1 次）

- server/jira-config.mjs:68
  - 舊：`throw new JiraConfigError("INVALID_JIRA_PROJECTS", "Jira 项目必须是最多 20 项的数组");`
  - 新：`throw new JiraConfigError("INVALID_JIRA_PROJECTS", "Jira 專案必須是最多 20 項的陣列");`

### 343. `文件无` → `檔案無`（1 次）

- server/jira-config.mjs:94
  - 舊：`throw new JiraConfigError("INVALID_JIRA_CONFIG", "Jira 配置文件无效");`
  - 新：`throw new JiraConfigError("INVALID_JIRA_CONFIG", "Jira 配置檔案無效");`

### 344. `无优` → `無優`（1 次）

- web/src/i18n.tsx:48
  - 舊：`none: "无优先级",`
  - 新：`none: "無優先順序",`

### 345. `无标签` → `無標籤`（1 次）

- web/src/components/TaskDetail.tsx:270
  - 舊：`: text("无标签", "No labels");`
  - 新：`: text("無標籤", "No labels");`

### 346. `旧会话规则处` → `舊會話規則處`（1 次）

- shared/taskboard-automation.mjs:121
  - 舊：``确认允许开始后，只有 threadId 和 threadBinding 都为空且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前认领。认领必须使用刚读取的 ve`
  - 新：``確認允許開始後，只有 threadId 和 threadBinding 都為空且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前認領。認領必須使用剛讀取的 v`

### 347. `时` → `稱時`（1 次）

- server/jira-integration.mjs:413
  - 舊：`"修改 Jira 地址或用户名时必须重新输入密码",`
  - 新：`"修改 Jira 地址或使用者名稱時必須重新輸入密碼",`

### 348. `时记` → `立時記`（1 次）

- web/src/components/AiChat.tsx:2922
  - 舊：`"Codex 会在新对话创建时记住当前项目。",`
  - 新：`"Codex 會在新對話建立時記住當前專案。",`

### 349. `时间线` → `時間線`（1 次）

- web/src/components/GanttView.tsx:524
  - 舊：`: text("创建议题后，可在这里安排时间线", "Create an issue to schedule it on the timeline")}</span>`
  - 新：`: text("建立議題後，可在這裡安排時間線", "Create an issue to schedule it on the timeline")}</span>`

### 350. `时间轴视图选项` → `時間軸檢視選項`（1 次）

- web/src/App.tsx:3659
  - 舊：`<button type="button" className="gantt-view-menu-trigger" aria-label={text("时间轴视图选项", "Tim`
  - 新：`<button type="button" className="gantt-view-menu-trigger" aria-label={text("時間軸檢視選項", "Tim`

### 351. `权限` → `許可權`（1 次）

- web/src/components/AiChat.tsx:3168
  - 舊：`aria-label={text("执行权限", "Execution permissions")}`
  - 新：`aria-label={text("執行許可權", "Execution permissions")}`

### 352. `条` → `條`（1 次）

- web/src/components/GanttView.tsx:523
  - 舊：`? text("当前条件下没有议题", "No issues match the current conditions")`
  - 新：`? text("當前條件下沒有議題", "No issues match the current conditions")`

### 353. `条历` → `條歷`（1 次）

- shared/taskboard-automation.mjs:114
  - 舊：`"确认旧会话 stale 后，必须先用 comment add 保存一条历史记录，并同时传 --thread-id、--binding-thread-id、--binding-co`
  - 新：`"確認舊會話 stale 後，必須先用 comment add 儲存一條歷史記錄，並同時傳 --thread-id、--binding-thread-id、--binding-co`

### 354. `条消` → `條訊`（1 次）

- web/src/components/AiChat.tsx:2910
  - 舊：`{text("重试上一条消息", "Retry the previous message")}`
  - 新：`{text("重試上一條訊息", "Retry the previous message")}`

### 355. `松开添加文件` → `鬆開新增檔案`（1 次）

- web/src/components/AiChat.tsx:2948
  - 舊：`{text("松开添加文件", "Drop files to add them")}`
  - 新：`{text("鬆開新增檔案", "Drop files to add them")}`

### 356. `查看输` → `檢視輸`（1 次）

- web/src/components/AiChat.tsx:906
  - 舊：`if (typeof event.data?.output === "string" && event.data.output.trim()) return text("查看输出"`
  - 新：`if (typeof event.data?.output === "string" && event.data.output.trim()) return text("檢視輸出"`

### 357. `标创` → `標`（1 次）

- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`

### 358. `标签数据` → `標籤資料`（1 次）

- web/src/components/DashboardView.tsx:1007
  - 舊：`<div className="dashboard-empty">{text("当前没有标签数据", "No label data")}</div>`
  - 新：`<div className="dashboard-empty">{text("當前沒有標籤資料", "No label data")}</div>`

### 359. `桥` → `橋`（1 次）

- web/src/App.tsx:1890
  - 舊：`"Taskboard 消息桥已关闭",`
  - 新：`"Taskboard 訊息橋已關閉",`

### 360. `添加关联议题` → `新增關聯議題`（1 次）

- web/src/components/TaskEditor.tsx:703
  - 舊：`<button className={relationMenu === "related" ? "is-open" : undefined} type="button" role=`
  - 新：`<button className={relationMenu === "related" ? "is-open" : undefined} type="button" role=`

### 361. `添加并` → `新增並對`（1 次）

- web/src/App.tsx:1091
  - 舊：`"请先在 Codex 中添加并映射该项目目录",`
  - 新：`"請先在 Codex 中新增並對映該專案目錄",`

### 362. `添加议题` → `新增議題`（1 次）

- web/src/App.tsx:3796
  - 舊：`{text("添加议题", "Add issue")}`
  - 新：`{text("新增議題", "Add issue")}`

### 363. `满` → `滿`（1 次）

- shared/taskboard-automation.mjs:103
  - 舊：`"完成 issue get 和 comment list 后、移动状态前，必须再次运行 issue get，并复核 relations.blockedBy 仍为空或其中每个依赖的 `
  - 新：`"完成 issue get 和 comment list 後、移動狀態前，必須再次執行 issue get，並複核 relations.blockedBy 仍為空或其中每個依賴的 `

### 364. `现问题` → `現問題`（1 次）

- web/src/App.tsx:882
  - 舊：`"加载议题时出现问题。",`
  - 新：`"載入議題時出現問題。",`

### 365. `电脑` → `電腦`（1 次）

- web/src/components/AiChat.tsx:257
  - 舊：`"danger-full-access": ["不受限制地访问互联网和您电脑上的任何文件", "Access the internet and any file on your c`
  - 新：`"danger-full-access": ["不受限制地訪問網際網路和您電腦上的任何檔案", "Access the internet and any file on your `

### 366. `盖该绑定` → `蓋該繫結`（1 次）

- shared/taskboard-automation.mjs:109
  - 舊：`"先检查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
  - 新：`"先檢查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`

### 367. `盘` → `盤`（1 次）

- web/src/App.tsx:3587
  - 舊：`{text("仪表盘", "Dashboard")}`
  - 新：`{text("儀表盤", "Dashboard")}`

### 368. `础项目` → `礎專案`（1 次）

- shared/taskboard-automation.mjs:110
  - 舊：``未绑定议题必须先从上述精确远程项目映射解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
  - 新：``未繫結議題必須先從上述精確遠端專案對映解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`

### 369. `确` → `確對`（1 次）

- shared/taskboard-automation.mjs:110
  - 舊：``未绑定议题必须先从上述精确远程项目映射解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
  - 新：``未繫結議題必須先從上述精確遠端專案對映解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`

### 370. `确认后` → `確認後`（1 次）

- shared/taskboard-automation.mjs:117
  - 舊：`"使用 Codex wait_threads 等待远程会话时，目标必须使用任务保存的 threadBinding.threadId 和 threadBinding.codexHos`
  - 新：`"使用 Codex wait_threads 等待遠端會話時，目標必須使用任務儲存的 threadBinding.threadId 和 threadBinding.codexHos`

### 371. `确认旧会话` → `確認舊會話`（1 次）

- shared/taskboard-automation.mjs:114
  - 舊：`"确认旧会话 stale 后，必须先用 comment add 保存一条历史记录，并同时传 --thread-id、--binding-thread-id、--binding-co`
  - 新：`"確認舊會話 stale 後，必須先用 comment add 儲存一條歷史記錄，並同時傳 --thread-id、--binding-thread-id、--binding-co`

### 372. `确认项目` → `確認專案`（1 次）

- shared/taskboard-automation.mjs:109
  - 舊：`"先检查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
  - 新：`"先檢查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`

### 373. `确记录` → `確記錄`（1 次）

- shared/taskboard-automation.mjs:110
  - 舊：``未绑定议题必须先从上述精确远程项目映射解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
  - 新：``未繫結議題必須先從上述精確遠端專案對映解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`

### 374. `积压` → `積壓`（1 次）

- server/project-summary.mjs:8
  - 舊：`backlog: "积压事项",`
  - 新：`backlog: "積壓事項",`

### 375. `称筛选项目` → `稱篩選專案`（1 次）

- web/src/App.tsx:3433
  - 舊：`{text("按名称筛选项目", "Filter projects by name")}`
  - 新：`{text("按名稱篩選專案", "Filter projects by name")}`

### 376. `筛选会` → `篩選會`（1 次）

- web/src/components/OtherTasksPanel.tsx:342
  - 舊：`? text("搜索和筛选会同步作用于所有状态。", "Search and filters apply to every status.")`
  - 新：`? text("搜尋和篩選會同步作用於所有狀態。", "Search and filters apply to every status.")`

### 377. `筛选项` → `篩選項`（1 次）

- web/src/components/TaskFilterMenu.tsx:535
  - 舊：`<div className="task-filter-no-results">{text("没有匹配的筛选项", "No matching filters")}</div>`
  - 新：`<div className="task-filter-no-results">{text("沒有匹配的篩選項", "No matching filters")}</div>`

### 378. `筛选项目` → `篩選專案`（1 次）

- web/src/App.tsx:3442
  - 舊：`placeholder={text("筛选项目…", "Filter projects…")}`
  - 新：`placeholder={text("篩選專案…", "Filter projects…")}`

### 379. `简体` → `簡體`（1 次）

- server/project-summary.mjs:42
  - 舊：`"要求：只输出一段 60 至 120 字的简体中文；直接说明当前进展、主要风险或阻碍、下一步重点；不要使用标题、列表或 Markdown；不要调用工具。",`
  - 新：`"要求：只輸出一段 60 至 120 字的簡體中文；直接說明當前進展、主要風險或阻礙、下一步重點；不要使用標題、列表或 Markdown；不要呼叫工具。",`

### 380. `索标签` → `尋標籤`（1 次）

- web/src/components/LabelPicker.tsx:153
  - 舊：`aria-label={text("搜索标签", "Search labels")}`
  - 新：`aria-label={text("搜尋標籤", "Search labels")}`

### 381. `索结` → `尋結`（1 次）

- server/jira-integration.mjs:233
  - 舊：`throw new ApiError(502, "INVALID_JIRA_RESPONSE", "Jira 搜索结果缺少下一页标记");`
  - 新：`throw new ApiError(502, "INVALID_JIRA_RESPONSE", "Jira 搜尋結果缺少下一頁標記");`

### 382. `紧` → `緊`（1 次）

- web/src/i18n.tsx:49
  - 舊：`urgent: "紧急",`
  - 新：`urgent: "緊急",`

### 383. `级发` → `級發`（1 次）

- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `

### 384. `终访问` → `終訪問`（1 次）

- server/jira-integration.mjs:197
  - 舊：`throw new ApiError(400, "JIRA_REDIRECT", "Jira 地址发生重定向，请填写最终访问地址");`
  - 新：`throw new ApiError(400, "JIRA_REDIRECT", "Jira 地址發生重定向，請填寫最終訪問地址");`

### 385. `终询问` → `終詢問`（1 次）

- web/src/components/AiChat.tsx:255
  - 舊：`"read-only": ["编辑外部文件和使用互联网时始终询问", "Always ask before editing external files or using the `
  - 新：`"read-only": ["編輯外部檔案和使用網際網路時始終詢問", "Always ask before editing external files or using the`

### 386. `经办` → `經辦`（1 次）

- server/app.mjs:2921
  - 舊：`throw new ApiError(409, "JIRA_ASSIGNEE_UNAVAILABLE", "请在 Jira 中修改经办人");`
  - 新：`throw new ApiError(409, "JIRA_ASSIGNEE_UNAVAILABLE", "請在 Jira 中修改經辦人");`

### 387. `绑定写` → `繫結寫`（1 次）

- shared/taskboard-automation.mjs:116
  - 舊：`"新建远程任务成功后，使用 ownedVersion 和显式 --if-version 再次移动到 in_progress；必须用完整 binding 参数保存 create_th`
  - 新：`"新建遠端任務成功後，使用 ownedVersion 和顯式 --if-version 再次移動到 in_progress；必須用完整 binding 引數儲存 create_th`

### 388. `绑定时` → `繫結時`（1 次）

- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`

### 389. `绑定议题处` → `繫結議題處`（1 次）

- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `

### 390. `给远程会话` → `給遠端會話`（1 次）

- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`

### 391. `继续时` → `繼續時`（1 次）

- shared/taskboard-automation.mjs:117
  - 舊：`"使用 Codex wait_threads 等待远程会话时，目标必须使用任务保存的 threadBinding.threadId 和 threadBinding.codexHos`
  - 新：`"使用 Codex wait_threads 等待遠端會話時，目標必須使用任務儲存的 threadBinding.threadId 和 threadBinding.codexHos`

### 392. `编辑于` → `編輯於`（1 次）

- web/src/components/TaskDetail.tsx:1410
  - 舊：``编辑于 ${exactTime(comment.updatedAt, locale)}`,`
  - 新：``編輯於 ${exactTime(comment.updatedAt, locale)}`,`

### 393. `编辑项目` → `編輯專案`（1 次）

- web/src/components/ProjectReadmeView.tsx:234
  - 舊：`aria-label={text("编辑项目文档", "Edit Project Docs")}`
  - 新：`aria-label={text("編輯專案文件", "Edit Project Docs")}`

### 394. `补偿` → `補償`（1 次）

- shared/taskboard-automation.mjs:115
  - 舊：`"仅当 send_message_to_thread 成功，或 create_thread 成功返回远程 threadId，才视为远程 worker 已确认。未绑定议题在 crea`
  - 新：`"僅當 send_message_to_thread 成功，或 create_thread 成功返回遠端 threadId，才視為遠端 worker 已確認。未繫結議題在 crea`

### 395. `视为` → `視為`（1 次）

- shared/taskboard-automation.mjs:116
  - 舊：`"新建远程任务成功后，使用 ownedVersion 和显式 --if-version 再次移动到 in_progress；必须用完整 binding 参数保存 create_th`
  - 新：`"新建遠端任務成功後，使用 ownedVersion 和顯式 --if-version 再次移動到 in_progress；必須用完整 binding 引數儲存 create_th`

### 396. `视为远程` → `視為遠端`（1 次）

- shared/taskboard-automation.mjs:115
  - 舊：`"仅当 send_message_to_thread 成功，或 create_thread 成功返回远程 threadId，才视为远程 worker 已确认。未绑定议题在 crea`
  - 新：`"僅當 send_message_to_thread 成功，或 create_thread 成功返回遠端 threadId，才視為遠端 worker 已確認。未繫結議題在 crea`

### 397. `计` → `計`（1 次）

- web/src/components/DashboardView.tsx:762
  - 舊：`: "暂无可计算的议题",`
  - 新：`: "暫無可計算的議題",`

### 398. `计划` → `計劃`（1 次）

- web/src/components/AiChat.tsx:800
  - 舊：`plan: ["执行计划", "Plan"],`
  - 新：`plan: ["執行計劃", "Plan"],`

### 399. `认领会` → `認領會`（1 次）

- shared/taskboard-automation.mjs:101
  - 舊：`"跳过带 ssh-import 标签的议题：它们是历史 SSH 会话的导入记录，不是新工作，认领会重复启动旧会话。所有 todo 都带该标签时本轮直接结束，不改状态、不暂停自动化。`
  - 新：`"跳過帶 ssh-import 標籤的議題：它們是歷史 SSH 會話的匯入記錄，不是新工作，認領會重複啟動舊會話。所有 todo 都帶該標籤時本輪直接結束，不改狀態、不暫停自動化。`

### 400. `认领发` → `認領發`（1 次）

- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`

### 401. `认领后` → `認領後`（1 次）

- shared/taskboard-automation.mjs:121
  - 舊：``确认允许开始后，只有 threadId 和 threadBinding 都为空且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前认领。认领必须使用刚读取的 ve`
  - 新：``確認允許開始後，只有 threadId 和 threadBinding 都為空且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前認領。認領必須使用剛讀取的 v`

### 402. `认领时保` → `認領時儲`（1 次）

- shared/taskboard-automation.mjs:125
  - 舊：`"执行完成并验证后，先用 comment add 记录关键改动、验证结果、执行结果和剩余风险，再使用 ownedVersion、显式 --if-version 和认领时保存的完整 `
  - 新：`"執行完成並驗證後，先用 comment add 記錄關鍵改動、驗證結果、執行結果和剩餘風險，再使用 ownedVersion、顯式 --if-version 和認領時儲存的完整 `

### 403. `认领议题` → `認領議題`（1 次）

- shared/taskboard-automation.mjs:115
  - 舊：`"仅当 send_message_to_thread 成功，或 create_thread 成功返回远程 threadId，才视为远程 worker 已确认。未绑定议题在 crea`
  - 新：`"僅當 send_message_to_thread 成功，或 create_thread 成功返回遠端 threadId，才視為遠端 worker 已確認。未繫結議題在 crea`

### 404. `让` → `讓`（1 次）

- web/src/App.tsx:3769
  - 舊：`"让 Codex 检查当前项目目录对应的对话，并整理任务状态。",`
  - 新：`"讓 Codex 檢查當前專案目錄對應的對話，並整理任務狀態。",`

### 405. `议题` → `立議題`（1 次）

- web/src/components/TaskEditor.tsx:779
  - 舊：`: text("创建议题", "Create issue")}`
  - 新：`: text("建立議題", "Create issue")}`

### 406. `议题后` → `立議題後`（1 次）

- web/src/components/GanttView.tsx:524
  - 舊：`: text("创建议题后，可在这里安排时间线", "Create an issue to schedule it on the timeline")}</span>`
  - 新：`: text("建立議題後，可在這裡安排時間線", "Create an issue to schedule it on the timeline")}</span>`

### 407. `议题属于` → `議題屬於`（1 次）

- web/src/components/IssueRelations.tsx:302
  - 舊：`<span className="issue-parent-prefix">{text("子议题属于", "Sub-issue of")}</span>`
  - 新：`<span className="issue-parent-prefix">{text("子議題屬於", "Sub-issue of")}</span>`

### 408. `议题编号` → `議題編號`（1 次）

- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`

### 409. `议题详` → `議題詳`（1 次）

- web/src/components/TaskDetail.tsx:1068
  - 舊：`aria-label={text(`${displayIdentifier} 议题详情`, `${displayIdentifier} issue details`)}`
  - 新：`aria-label={text(`${displayIdentifier} 議題詳情`, `${displayIdentifier} issue details`)}`

### 410. `议题贡献图` → `議題貢獻圖`（1 次）

- web/src/components/DashboardView.tsx:935
  - 舊：`<div className="dashboard-contribution-grid" aria-label={text("过去一年议题贡献图", "Issue contribu`
  - 新：`<div className="dashboard-contribution-grid" aria-label={text("過去一年議題貢獻圖", "Issue contribu`

### 411. `议题链接` → `議題連結`（1 次）

- web/src/components/TaskDetail.tsx:1715
  - 舊：`text("议题链接已复制。", "Issue link copied."),`
  - 新：`text("議題連結已複製。", "Issue link copied."),`

### 412. `记录关键` → `記錄關鍵`（1 次）

- shared/taskboard-automation.mjs:125
  - 舊：`"执行完成并验证后，先用 comment add 记录关键改动、验证结果、执行结果和剩余风险，再使用 ownedVersion、显式 --if-version 和认领时保存的完整 `
  - 新：`"執行完成並驗證後，先用 comment add 記錄關鍵改動、驗證結果、執行結果和剩餘風險，再使用 ownedVersion、顯式 --if-version 和認領時儲存的完整 `

### 413. `记录响应` → `記錄響應`（1 次）

- shared/taskboard-automation.mjs:121
  - 舊：``确认允许开始后，只有 threadId 和 threadBinding 都为空且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前认领。认领必须使用刚读取的 ve`
  - 新：``確認允許開始後，只有 threadId 和 threadBinding 都為空且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前認領。認領必須使用剛讀取的 v`

### 414. `记录实际` → `記錄實際`（1 次）

- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `

### 415. `许并发` → `許併傳`（1 次）

- web/src/components/AiChat.tsx:3372
  - 舊：`{text("允许并发送", "Allow and send")}`
  - 新：`{text("允許併傳送", "Allow and send")}`

### 416. `访问互联网` → `訪問網際網路`（1 次）

- web/src/components/AiChat.tsx:257
  - 舊：`"danger-full-access": ["不受限制地访问互联网和您电脑上的任何文件", "Access the internet and any file on your c`
  - 新：`"danger-full-access": ["不受限制地訪問網際網路和您電腦上的任何檔案", "Access the internet and any file on your `

### 417. `访问权限` → `訪問許可權`（1 次）

- web/src/components/AiChat.tsx:220
  - 舊：`"danger-full-access": ["完全访问权限", "Full access"],`
  - 新：`"danger-full-access": ["完全訪問許可權", "Full access"],`

### 418. `评论写` → `評論寫`（1 次）

- shared/taskboard-automation.mjs:114
  - 舊：`"确认旧会话 stale 后，必须先用 comment add 保存一条历史记录，并同时传 --thread-id、--binding-thread-id、--binding-co`
  - 新：`"確認舊會話 stale 後，必須先用 comment add 儲存一條歷史記錄，並同時傳 --thread-id、--binding-thread-id、--binding-co`

### 419. `评论后` → `評論後`（1 次）

- web/src/components/ProjectAutomationMenu.tsx:309
  - 舊：`"当前待办任务都需要等待，已暂停本轮自动认领。新增可执行任务，或更新任务说明、最新评论后，将自动重新判断。",`
  - 新：`"當前待辦任務都需要等待，已暫停本輪自動認領。新增可執行任務，或更新任務說明、最新評論後，將自動重新判斷。",`

### 420. `询问` → `詢問`（1 次）

- web/src/components/AiChat.tsx:2988
  - 舊：`data-placeholder={text("询问 Codex", "Ask Codex")}`
  - 新：`data-placeholder={text("詢問 Codex", "Ask Codex")}`

### 421. `该优` → `該優`（1 次）

- server/jira-integration.mjs:379
  - 舊：`"Jira 中没有可映射到该优先级的选项",`
  - 新：`"Jira 中沒有可對映到該優先順序的選項",`

### 422. `该对话绑定` → `該對話繫結`（1 次）

- web/src/App.tsx:2948
  - 舊：`"该对话绑定的 SSH 远程项目或主机当前不可用。",`
  - 新：`"該對話繫結的 SSH 遠端專案或主機當前不可用。",`

### 423. `该旧` → `該舊`（1 次）

- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `

### 424. `该议题后续` → `該議題後續`（1 次）

- shared/taskboard-automation.mjs:109
  - 舊：`"先检查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`
  - 新：`"先檢查 issue get 的 projectId、version、status、archivedAt、threadId 和 threadBinding。完整 threadBin`

### 425. `该议题绑定` → `該議題繫結`（1 次）

- shared/taskboard-automation.mjs:124
  - 舊：`"若议题已绑定 branch 或 worktree，必须在该议题绑定的开发上下文执行，避免并行 Agent 修改同一工作目录。",`
  - 新：`"若議題已繫結 branch 或 worktree，必須在該議題繫結的開發上下文執行，避免並行 Agent 修改同一工作目錄。",`

### 426. `该项` → `該項`（1 次）

- shared/taskboard-automation.mjs:110
  - 舊：``未绑定议题必须先从上述精确远程项目映射解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
  - 新：``未繫結議題必須先從上述精確遠端專案對映解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`

### 427. `该项目还` → `該專案還`（1 次）

- web/src/App.tsx:4111
  - 舊：``该项目还有 ${projectDeleteIssueCount} 个议题（包含已归档议题）。请先移动或删除这些议题。`,`
  - 新：``該專案還有 ${projectDeleteIssueCount} 個議題（包含已歸檔議題）。請先移動或刪除這些議題。`,`

### 428. `该项视为` → `該項視為`（1 次）

- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `

### 429. `请为议题` → `請為議題`（1 次）

- web/src/components/TaskEditor.tsx:358
  - 舊：`"请为议题填写一个简短、明确的标题。",`
  - 新：`"請為議題填寫一個簡短、明確的標題。",`

### 430. `请将` → `請將`（1 次）

- web/src/App.tsx:3782
  - 舊：`"只检查当前项目目录对应的 Codex 对话。请将其中已完成、处理中和待执行的任务整理并导入当前项目的 Taskboard。",`
  - 新：`"只檢查當前專案目錄對應的 Codex 對話。請將其中已完成、處理中和待執行的任務整理並匯入當前專案的 Taskboard。",`

### 431. `请选择项目` → `請選擇專案`（1 次）

- web/src/components/TaskEditor.tsx:352
  - 舊：`setError(["请选择项目。", "Select a project."]);`
  - 新：`setError(["請選擇專案。", "Select a project."]);`

### 432. `贡献` → `貢獻`（1 次）

- web/src/components/DashboardView.tsx:880
  - 舊：`<header><span>{text("角色贡献", "Role contributions")}</span><b>{roleContributions.length}</b>`
  - 新：`<header><span>{text("角色貢獻", "Role contributions")}</span><b>{roleContributions.length}</b>`

### 433. `贡献图` → `貢獻圖`（1 次）

- web/src/components/DashboardView.tsx:916
  - 舊：`<header><span>{text("贡献图", "Contribution chart")}</span></header>`
  - 新：`<header><span>{text("貢獻圖", "Contribution chart")}</span></header>`

### 434. `贡献强` → `貢獻強`（1 次）

- web/src/components/DashboardView.tsx:953
  - 舊：`<div className="dashboard-contribution-legend" aria-label={text("贡献强度图例", "Contribution in`
  - 新：`<div className="dashboard-contribution-legend" aria-label={text("貢獻強度圖例", "Contribution in`

### 435. `败时` → `敗時`（1 次）

- shared/taskboard-automation.mjs:115
  - 舊：`"仅当 send_message_to_thread 成功，或 create_thread 成功返回远程 threadId，才视为远程 worker 已确认。未绑定议题在 crea`
  - 新：`"僅當 send_message_to_thread 成功，或 create_thread 成功返回遠端 threadId，才視為遠端 worker 已確認。未繫結議題在 crea`

### 436. `账户无` → `賬戶無`（1 次）

- web/src/components/ProjectAutomationMenu.tsx:223
  - 舊：`: text("当前账户无法读取额度", "This account cannot read quota information.")`
  - 新：`: text("當前賬戶無法讀取額度", "This account cannot read quota information.")`

### 437. `贴板` → `貼簿`（1 次）

- web/src/App.tsx:2901
  - 舊：`setActionError(text("无法写入剪贴板。", "Could not write to the clipboard."));`
  - 新：`setActionError(text("無法寫入剪貼簿。", "Could not write to the clipboard."));`

### 438. `轮当` → `輪當`（1 次）

- shared/taskboard-automation.mjs:115
  - 舊：`"仅当 send_message_to_thread 成功，或 create_thread 成功返回远程 threadId，才视为远程 worker 已确认。未绑定议题在 crea`
  - 新：`"僅當 send_message_to_thread 成功，或 create_thread 成功返回遠端 threadId，才視為遠端 worker 已確認。未繫結議題在 crea`

### 439. `轻` → `輕`（1 次）

- web/src/components/ProjectAutomationMenu.tsx:45
  - 舊：`low: ["轻度", "Low"],`
  - 新：`low: ["輕度", "Low"],`

### 440. `迁` → `遷`（1 次）

- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `

### 441. `过带` → `過帶`（1 次）

- shared/taskboard-automation.mjs:101
  - 舊：`"跳过带 ssh-import 标签的议题：它们是历史 SSH 会话的导入记录，不是新工作，认领会重复启动旧会话。所有 todo 都带该标签时本轮直接结束，不改状态、不暂停自动化。`
  - 新：`"跳過帶 ssh-import 標籤的議題：它們是歷史 SSH 會話的匯入記錄，不是新工作，認領會重複啟動舊會話。所有 todo 都帶該標籤時本輪直接結束，不改狀態、不暫停自動化。`

### 442. `过并报` → `過並報`（1 次）

- shared/taskboard-automation.mjs:102
  - 舊：`"每次仅处理一个符合依赖条件的 todo：选定后先用 issue get 读取最新议题内容，并用 comment list 读取全部评论。根据描述和最新评论判断是否允许开始；若其中`
  - 新：`"每次僅處理一個符合依賴條件的 todo：選定後先用 issue get 讀取最新議題內容，並用 comment list 讀取全部評論。根據描述和最新評論判斷是否允許開始；若其中`

### 443. `过并结` → `過並結`（1 次）

- shared/taskboard-automation.mjs:103
  - 舊：`"完成 issue get 和 comment list 后、移动状态前，必须再次运行 issue get，并复核 relations.blockedBy 仍为空或其中每个依赖的 `
  - 新：`"完成 issue get 和 comment list 後、移動狀態前，必須再次執行 issue get，並複核 relations.blockedBy 仍為空或其中每個依賴的 `

### 444. `这个` → `這個`（1 次）

- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`

### 445. `这个议题` → `這個議題`（1 次）

- web/src/components/TaskEditor.tsx:404
  - 舊：`: ["无法保存这个议题。", "Could not save this issue."]);`
  - 新：`: ["無法儲存這個議題。", "Could not save this issue."]);`

### 446. `这条评论` → `這條評論`（1 次）

- web/src/components/TaskDetail.tsx:1942
  - 舊：`<h2 id="delete-comment-title">{text("删除这条评论？", "Delete this comment?")}</h2>`
  - 新：`<h2 id="delete-comment-title">{text("刪除這條評論？", "Delete this comment?")}</h2>`

### 447. `这里` → `這裡`（1 次）

- web/src/components/GanttView.tsx:524
  - 舊：`: text("创建议题后，可在这里安排时间线", "Create an issue to schedule it on the timeline")}</span>`
  - 新：`: text("建立議題後，可在這裡安排時間線", "Create an issue to schedule it on the timeline")}</span>`

### 448. `远程` → `立遠端`（1 次）

- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`

### 449. `远程会话时` → `遠端會話時`（1 次）

- shared/taskboard-automation.mjs:117
  - 舊：`"使用 Codex wait_threads 等待远程会话时，目标必须使用任务保存的 threadBinding.threadId 和 threadBinding.codexHos`
  - 新：`"使用 Codex wait_threads 等待遠端會話時，目標必須使用任務儲存的 threadBinding.threadId 和 threadBinding.codexHos`

### 450. `远程会话运` → `遠端會話執`（1 次）

- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`

### 451. `远程对话` → `遠端對話`（1 次）

- web/src/App.tsx:2963
  - 舊：`"请在 Codex App 中打开该 SSH 远程对话。",`
  - 新：`"請在 Codex App 中開啟該 SSH 遠端對話。",`

### 452. `连接后` → `連線後`（1 次）

- server/jira-integration.mjs:267
  - 舊：`"当前 Jira 地址指向了另一个实例，请重新连接后再操作",`
  - 新：`"當前 Jira 地址指向了另一個例項，請重新連線後再操作",`

### 453. `连接并` → `連線並`（1 次）

- web/src/components/JiraConnectionDialog.tsx:147
  - 舊：`: text("连接并同步", "Connect and sync")}`
  - 新：`: text("連線並同步", "Connect and sync")}`

### 454. `连接当` → `連線當`（1 次）

- server/app.mjs:2012
  - 舊：`"Jira 连接当前仅支持本地数据模式，请先退出云端协作模式",`
  - 新：`"Jira 連線當前僅支援本地資料模式，請先退出雲端協作模式",`

### 455. `连接接口` → `連線介面`（1 次）

- server/app.mjs:2001
  - 舊：`throw new ApiError(400, "UNKNOWN_QUERY_PARAMETER", "Jira 连接接口不接受查询参数");`
  - 新：`throw new ApiError(400, "UNKNOWN_QUERY_PARAMETER", "Jira 連線介面不接受查詢引數");`

### 456. `选择关系议题` → `選擇關係議題`（1 次）

- web/src/components/TaskEditor.tsx:705
  - 舊：`<div className="issue-relation-popover task-create-relation-submenu" aria-label={text("选择关`
  - 新：`<div className="issue-relation-popover task-create-relation-submenu" aria-label={text("選擇關`

### 457. `选择项目` → `選擇專案`（1 次）

- web/src/App.tsx:1037
  - 舊：`return { unavailableReason: text("请先选择项目", "Select a project first") };`
  - 新：`return { unavailableReason: text("請先選擇專案", "Select a project first") };`

### 458. `钟` → `鐘`（1 次）

- web/src/components/ProjectAutomationMenu.tsx:237
  - 舊：`label: text(`${minutes} 分钟`, `${minutes} min`),`
  - 新：`label: text(`${minutes} 分鐘`, `${minutes} min`),`

### 459. `钟检` → `鐘檢`（1 次）

- shared/taskboard-automation.mjs:128
  - 舊：``[$manage-taskboard](${request.skillPath}) e-taskboard 每 ${request.intervalMinutes} 分钟检查任务`
  - 新：``[$manage-taskboard](${request.skillPath}) e-taskboard 每 ${request.intervalMinutes} 分鐘檢查任務`

### 460. `随后` → `隨後`（1 次）

- shared/taskboard-automation.mjs:115
  - 舊：`"仅当 send_message_to_thread 成功，或 create_thread 成功返回远程 threadId，才视为远程 worker 已确认。未绑定议题在 crea`
  - 新：`"僅當 send_message_to_thread 成功，或 create_thread 成功返回遠端 threadId，才視為遠端 worker 已確認。未繫結議題在 crea`

### 461. `页标记` → `頁標記`（1 次）

- server/jira-integration.mjs:233
  - 舊：`throw new ApiError(502, "INVALID_JIRA_RESPONSE", "Jira 搜索结果缺少下一页标记");`
  - 新：`throw new ApiError(502, "INVALID_JIRA_RESPONSE", "Jira 搜尋結果缺少下一頁標記");`

### 462. `项时` → `項時`（1 次）

- shared/taskboard-automation.mjs:110
  - 舊：``未绑定议题必须先从上述精确远程项目映射解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`
  - 新：``未繫結議題必須先從上述精確遠端專案對映解析 actualTarget。若 developmentContext.type 是 worktree，只保留 codexProjectK`

### 463. `项目后` → `專案後`（1 次）

- web/src/components/AiChat.tsx:2925
  - 舊：`: text("进入项目后可以新建对话。", "Open a project to start a new chat.")}</p>`
  - 新：`: text("進入專案後可以新建對話。", "Open a project to start a new chat.")}</p>`

### 464. `项目文件` → `專案檔案`（1 次）

- shared/taskboard-automation.mjs:107
  - 舊：``本自动化仅在本机作为任务面板控制器运行；实际开发必须派发到 Codex SSH 远程项目。导入项目的基础 identity 是 projectId=${JSON.stringif`
  - 新：``本自動化僅在本機作為任務面板控制器執行；實際開發必須派發到 Codex SSH 遠端專案。匯入專案的基礎 identity 是 projectId=${JSON.stringif`

### 465. `项目筛选` → `專案篩選`（1 次）

- web/src/App.tsx:3448
  - 舊：`aria-label={text("清除项目筛选", "Clear project filter")}`
  - 新：`aria-label={text("清除專案篩選", "Clear project filter")}`

### 466. `项目还没` → `專案還沒`（1 次）

- web/src/App.tsx:3767
  - 舊：`<h2>{text("当前项目还没有任务", "This project has no issues yet")}</h2>`
  - 新：`<h2>{text("當前專案還沒有任務", "This project has no issues yet")}</h2>`

### 467. `须传` → `須傳`（1 次）

- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`

### 468. `预计` → `預計`（1 次）

- web/src/components/ProjectAutomationMenu.tsx:212
  - 舊：``额度已用尽，预计 ${formatResetTime(quota.resetsAt, locale)} 恢复`,`
  - 新：``額度已用盡，預計 ${formatResetTime(quota.resetsAt, locale)} 恢復`,`

### 469. `领` → `領`（1 次）

- shared/taskboard-automation.mjs:121
  - 舊：``确认允许开始后，只有 threadId 和 threadBinding 都为空且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前认领。认领必须使用刚读取的 ve`
  - 新：``確認允許開始後，只有 threadId 和 threadBinding 都為空且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前認領。認領必須使用剛讀取的 v`

### 470. `验旧会话` → `驗舊會話`（1 次）

- shared/taskboard-automation.mjs:123
  - 舊：``若首次 issue get 返回完整 threadBinding，议题已绑定原会话：不要在当前自动化会话认领；只能使用保存的 threadId 和 codexHostId 调用 `
  - 新：``若首次 issue get 返回完整 threadBinding，議題已繫結原會話：不要在當前自動化會話認領；只能使用儲存的 threadId 和 codexHostId 呼叫 `

### 471. `验证并` → `驗證並`（1 次）

- shared/taskboard-automation.mjs:113
  - 舊：`"认领成功后，已有完整 threadBinding 时，只能使用其保存的 threadId 和 codexHostId 调用 Codex send_message_to_threa`
  - 新：`"認領成功後，已有完整 threadBinding 時，只能使用其儲存的 threadId 和 codexHostId 呼叫 Codex send_message_to_threa`

### 472. `骤` → `驟`（1 次）

- shared/taskboard-automation.mjs:111
  - 舊：`"确认允许开始后，只有未绑定且仍为未归档 todo 的议题才可在读取代码、下载附件、分析或实施前，由当前本地控制器使用刚读取的 version 移到 in_progress。已有完`
  - 新：`"確認允許開始後，只有未繫結且仍為未歸檔 todo 的議題才可在讀取程式碼、下載附件、分析或實施前，由當前本地控制器使用剛讀取的 version 移到 in_progress。已有`

### 473. `默认隐` → `預設隱`（1 次）

- web/src/components/BoardCardDisplayMenu.tsx:325
  - 舊：`? text("遇到阻碍（默认隐藏）", "Blocked (hidden by default)")`
  - 新：`? text("遇到阻礙（預設隱藏）", "Blocked (hidden by default)")`

