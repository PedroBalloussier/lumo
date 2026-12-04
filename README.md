# Lumo

Montra de eventos em Lisboa (concertos, teatro, festas, fado…). A Lumo não vende bilhetes: o botão **Bilhetes** abre o site oficial de venda ou do evento.

Esta é a versão de teste (PWA). Os eventos vêm de uma tabela `events` no Supabase, carregada uma vez com eventos reais de 4 a 20 de dezembro de 2026 (`data/`).

## Instalar no telemóvel

**iPhone (Safari):** abre o link da app → botão Partilhar → **Adicionar ao ecrã principal**.

**Android (Chrome):** abre o link → menu ⋮ → **Instalar app** (ou "Adicionar ao ecrã principal").

## Estrutura

- `index.html` — a app (um só ficheiro, gerado a partir do mockup com `tools/build_app.py`)
- `manifest.webmanifest`, `sw.js`, `icons/` — PWA
- `data/events_2026-12.tsv` e `data/seed_2026-12.sql` — primeira recolha de eventos

A chave do Supabase em `index.html` é a chave pública (publishable). A tabela só permite leitura pública (RLS).

## Contas

Login real com Supabase Auth (email + palavra-passe; Google quando o fornecedor estiver ligado no Supabase). O modo convidado continua. Com conta, o perfil (nome, género, gostos, swipes, eventos "Vou", guardados, foto) fica na tabela `profiles` e os amigos em `friendships` / `invites`, todos com RLS: cada pessoa só lê e muda os seus dados. Os amigos só veem nome, @ID, foto e os eventos "Vou" (se a partilha estiver ligada), através da função `my_social()`. Fotos de perfil no bucket `avatars`. O código está em `tools/auth_block.js` (embutido no `index.html` pelo `build_app.py`).

## Próximos passos

- Recolha automática e regular de eventos (fase 2)
- Google Play: empacotar a PWA como TWA (Bubblewrap) e publicar com uma conta Google Play Developer
