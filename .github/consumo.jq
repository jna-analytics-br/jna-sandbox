# Destino no sandbox: .github/consumo.jq. Do execution_file do action tira só números; campo ausente vira null.
def n: if type == "number" and . >= 0 then . else null end;
(if type == "array" then map(select(type == "object" and .type == "result")) | last else null end) as $r
| {custo: ($r.total_cost_usd | n),
   entrada: (if $r.usage.input_tokens == null then null else
     [$r.usage.input_tokens, $r.usage.cache_creation_input_tokens, $r.usage.cache_read_input_tokens] | map(n // 0) | add end),
   saida: ($r.usage.output_tokens | n), turnos: ($r.num_turns | n),
   duracao: ($r.duration_ms | n | if . then . / 1000 | round else null end)}
