# Affiliate Helper - CJ联盟任务数据采集服务

## 部署

1. Fork 或 Clone 本仓库到 GitHub
2. 在 Vercel 新建 Web Service，关联此 GitHub 仓库
3. 在 Vercel 环境变量中设置：

```
CJ_API_TOKEN=你的CJ开发者API令牌
```

4. 保存，Vercel 会自动部署项目，启动端口为 $PORT
5. 部署成功后，访问：

```
https://your-vercel-domain/cj/commissions?startDate=2025-08-01&endDate=2025-08-07
```

即可获取 CJ 佣金数据 JSON
