# MCResourcePack

Resource pack único do servidor (Paper 26.3). O `server.properties` aceita só uma URL de pack, então as texturas de todos os plugins ficam juntas aqui.

## Estrutura

```
pack/
  pack.mcmeta
  assets/
    gabrowired/        <- MCCustomItems
    <outro-plugin>/    <- um namespace por plugin, para não haver conflito de nomes
```

Para adicionar as armas de outro plugin, crie `pack/assets/<namespace-do-plugin>/` com `items/`, `models/item/` e `textures/item/`, e use `<namespace>:<item>` como item model no plugin.

## Publicar uma mudança

```bash
py build.py              # gera server-pack.zip e mostra o sha1
git add -A && git commit -m "..." && git push
```

Depois, no servidor, atualize `resource-pack-sha1` no `server.properties` com o novo sha1 e reinicie (`systemctl restart minecraft`). Sem trocar o sha1, os clientes continuam usando a versão em cache.

URL usada no servidor:
`https://raw.githubusercontent.com/gabroverflow/MCResourcePack/main/server-pack.zip`
