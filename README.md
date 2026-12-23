# 人力资源管理系统

员工档案管理的服务端基础版本，包含登录、员工档案增删改查、部门筛选和分级权限。界面与提示均为中文。

## 功能

- 员工档案：工号、姓名、部门、职位、联系方式、入职日期和在职状态。
- 搜索与筛选：按姓名/工号/职位搜索，按部门和在职状态筛选。
- 权限：`HR管理员` 可管理档案；`HR只读` 仅可查看；超级用户管理账号和权限。
- 使用 Django 内置认证、密码哈希、CSRF 防护和会话机制；不提供默认账号或默认密码。

## 本地开发

需要 Python 3.12 或更新版本。

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:DJANGO_DEBUG = "true"
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Linux/macOS:

```bash
source .venv/bin/activate
pip install -r requirements.txt
export DJANGO_DEBUG=true
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

打开 <http://127.0.0.1:8000/> 登录。创建超级用户后，可在 `/admin/` 创建 HR 用户，并将其加入 `HR管理员` 或 `HR只读` 组。HR 权限组会在首次迁移时创建。

## 正式部署前

此仓库是应用代码，不包含已运行的线上服务。正式部署前必须：

1. 使用 PostgreSQL；将 `.env.example` 中的变量配置到应用进程环境，并设置 `DB_ENGINE=postgresql`。应用不会自动读取 `.env` 文件。
2. 设置高强度随机 `DJANGO_SECRET_KEY`、准确的 `DJANGO_ALLOWED_HOSTS`，保持 `DJANGO_DEBUG=false`。
3. 运行 `python manage.py collectstatic`，通过 HTTPS 反向代理部署；限制 `/admin/` 的访问，并为登录入口配置速率限制。
4. 制定数据库备份、恢复和员工个人信息保留策略。
5. 按实际组织要求评审访问角色、审计/导出需求及适用的隐私合规要求。

HSTS 子域和浏览器预加载未默认启用；只有在确认整个组织域名空间都强制使用 HTTPS 后，才应启用相应选项。
不要把真实员工数据、生产密钥或 `.env` 文件提交到 Git。开发环境默认使用本地 SQLite；不要将 SQLite 文件当作多人生产环境数据库。
