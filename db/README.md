# MAQuant Database

MySQL 数据库配置与初始化

## 目录结构

```
db/
├── init/                    # 初始化脚本
│   └── 01-init-schema.sql   # 数据库表结构
├── data/                    # MySQL 数据目录
├── docker-compose.yml       # 容器编排
└── .env                    # 环境变量
```

## 启动

```bash
cd db
docker-compose up -d
```

## 连接

- 主机: localhost
- 端口: 3306
- 用户: root
- 密码: (见 .env)
