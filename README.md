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

## Próximos passos

- Recolha automática e regular de eventos (fase 2)
- Contas reais e amigos no Supabase (hoje login e amigos são simulados)
- Google Play: empacotar a PWA como TWA (Bubblewrap) e publicar com uma conta Google Play Developer
