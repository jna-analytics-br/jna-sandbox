#!/usr/bin/env bash
# Destino no sandbox: .github/hub.sh. Fala com o JNA Hub nos jobs sem agente. Uso: hub.sh autorizar | consumo
set -euo pipefail
base=$(jq -n --arg r "$GITHUB_REPOSITORY" --argjson run "$GITHUB_RUN_ID" --argjson t "$GITHUB_RUN_ATTEMPT" --argjson i "$ISSUE" \
  '{repositorio: $r, run: $run, tentativa: $t, issue: $i}')
enviar() { # função, corpo. A chave vai pela entrada padrão, não pela linha de comando.
  printf 'header = "Authorization: Bearer %s"\n' "$CHAVE" | curl --config - --silent --show-error --fail --max-time 10 \
    -H 'Content-Type: application/json' --data "$2" "$HUB_FUNCOES_URL/$1"
}
case "$1" in
  autorizar)
    # Só diz qual é o run: workflow, ator e issue o Hub confere no GitHub.
    pedido=$(jq -c . <<<"$base")
    # O Hub grava o número da issue logo depois de criá-la: "sem_reserva" pode ser só essa diferença de tempo.
    for espera in 0 10 20; do
      sleep "$espera"
      r=$(enviar interruptor "$pedido") || r='{}'
      if jq -e '.autorizado == true' <<<"$r" >/dev/null; then echo "Autorizado pelo JNA Hub."; exit 0; fi
      motivo=$(jq -r '.motivo // "sem_resposta"' <<<"$r")
      [[ "$motivo" == sem_reserva || "$motivo" == sem_resposta ]] || break
    done
    echo "::error::O JNA Hub não autorizou este run ($motivo)."; exit 1 ;;
  consumo)
    corpo=$(jq -c --argjson b "$base" '$b + {custo, entrada, saida, turnos, duracao}' <<<"${CONSUMO:-"{}"}" 2>/dev/null) || corpo=$base
    for espera in 0 5 15; do
      sleep "$espera"
      if enviar registrar-consumo "$corpo"; then exit 0; fi
    done
    echo "::error::Consumo não registrado; o Hub segue contando o teto."; exit 1 ;;
  *) exit 2 ;;
esac
