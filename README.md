# 葛家韬 · Jiatao Ge

[jiatao.me](https://jiatao.me) 的静态网站，使用原生 HTML 和 CSS，无需安装依赖或构建。

在仓库根目录运行以下命令，然后打开 [本地首页](http://127.0.0.1:8000/)。

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory docs
```

修改 `docs/index.html` 编辑首页，修改 `docs/blog/`、`docs/projects/` 和 `docs/resources/` 下的 `index.html` 编辑各个栏目。所有页面共用 `docs/style.css`。保存后刷新浏览器即可预览，按 Ctrl+C 停止服务。

推送到 `main` 会触发 GitHub Actions，将 `docs/` 内的文件同步到线上。只在此目录中放置可公开的文件。
