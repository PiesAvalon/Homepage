# 葛家韬 · Jiatao Ge

[jiatao.me](https://jiatao.me) 的静态网站，使用原生 HTML 和 CSS，无需安装依赖或构建。

在仓库根目录运行以下命令，然后打开 [本地首页](http://127.0.0.1:8000/)。

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory docs
```

修改 `docs/index.html` 编辑首页，修改 `docs/blog/`、`docs/projects/` 和 `docs/resources/` 下的 `index.html` 编辑各个栏目。所有页面共用 `docs/style.css`。保存后刷新浏览器即可预览，按 Ctrl+C 停止服务。

推送到 `main` 会触发 GitHub Actions，将 `docs/` 内的文件同步到线上。只在此目录中放置可公开的文件。

## 搜索引擎收录

- [robots.txt](https://jiatao.me/robots.txt) 允许抓取公开内容，并指向 [sitemap.xml](https://jiatao.me/sitemap.xml)。站点地图目前只列个人首页。以后希望主动提交某个栏目时，在地图里加上该页的完整规范网址。
- 每页的 `<title>` 和 `description` 用中英文概括内容，`rel="canonical"` 指定首选网址。例如，首页使用 `https://jiatao.me/`，避免把 `/index.html` 当作另一个版本。
- 首页使用 `ProfilePage` 和 `Person` 的 JSON-LD，标明姓名、学校、学院和 GitHub 账号。修改个人资料时，请同时更新页面正文和这些字段。
- 部署成功后，独立的 `indexnow` 任务核对线上首页、爬虫规则、站点地图和验证文件，再将地图中的网址提交给 IndexNow。根目录下以 32 位十六进制字符串命名的 `.txt` 文件用于公开验证站点归属，文件名和内容需匹配。HTTP 200 表示已收到，202 表示已收到且等待验证。二者均不保证收录。

## 静态文件与 404

服务器上的 Nginx 在该站点的 `location /` 中使用以下规则。迁移服务器时应保留这条规则，以便让已删除的文件和无效网址返回 HTTP 404。

```nginx
try_files $uri $uri/ =404;
```

GitHub Actions 仅同步静态文件，不改写服务器的 Nginx 配置。
