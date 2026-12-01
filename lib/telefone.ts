/**
 * O telefone do formulário de contato.
 *
 * O CRM da Sotheby's (SIGAV) só reconhece o telefone no formato 55DD987654321: só números,
 * com o código do Brasil (55), o DDD e o número. Pedido de quem cuida do CRM, 01/12/2026.
 * Antes disso o campo era livre e chegava de todo jeito: "11963424966", "(11) 94018-0745",
 * "+5511979504145".
 *
 * O campo do site pede o número brasileiro com DDD e o formata enquanto a pessoa digita.
 * Quem mora fora começa com "+" e o código do país: aí vale qualquer número de 8 a 15
 * dígitos, que vai ao CRM do mesmo jeito, só números com o código do país.
 */

/** DDDs que existem no Brasil (Anatel) */
const DDDS = new Set([
  11, 12, 13, 14, 15, 16, 17, 18, 19, 21, 22, 24, 27, 28, 31, 32, 33, 34, 35, 37, 38, 41, 42, 43, 44, 45, 46, 47,
  48, 49, 51, 53, 54, 55, 61, 62, 63, 64, 65, 66, 67, 68, 69, 71, 73, 74, 75, 77, 79, 81, 82, 83, 84, 85, 86, 87,
  88, 89, 91, 92, 93, 94, 95, 96, 97, 98, 99,
]);

function internacional(valor: string) {
  const v = valor.trim();
  return v.startsWith('+') || v.replace(/\D/g, '').startsWith('00');
}

/** DDD + número, sem o 55 e sem o zero da operadora, do jeito que a pessoa colou ou digitou */
function nacional(valor: string) {
  let digitos = valor.replace(/\D/g, '').replace(/^0+/, '');
  // colou com o código do país (55 + DDD + número): o DDD sozinho nunca passa de 11 dígitos com o número
  if (digitos.length > 11 && digitos.startsWith('55')) digitos = digitos.slice(2);
  return digitos;
}

/**
 * O número no formato do CRM: 55 + DDD + número (12 ou 13 dígitos), ou, para quem mora fora,
 * o código do país e o número, só dígitos. null quando não é um telefone válido.
 */
export function telefoneNoPadrao(valor: string): string | null {
  if (!valor) return null;
  if (internacional(valor)) {
    const digitos = valor.replace(/\D/g, '').replace(/^00/, '');
    if (digitos.startsWith('55')) return telefoneNoPadrao(digitos.slice(2));
    return digitos.length >= 8 && digitos.length <= 15 ? digitos : null;
  }
  const d = nacional(valor);
  if (d.length !== 10 && d.length !== 11) return null;
  if (!DDDS.has(Number(d.slice(0, 2)))) return null;
  // celular tem 9 dígitos e começa com 9; fixo tem 8 e começa de 2 a 5
  if (d.length === 11 && d[2] !== '9') return null;
  if (d.length === 10 && !/[2-5]/.test(d[2])) return null;
  return `55${d}`;
}

/** A máscara do campo enquanto a pessoa digita: (11) 98765-4321, ou +código e número para quem mora fora */
export function mascaraDoTelefone(valor: string) {
  if (internacional(valor)) return '+' + valor.replace(/\D/g, '').replace(/^00/, '').slice(0, 15);
  const d = nacional(valor).slice(0, 11);
  if (d.length === 0) return '';
  if (d.length <= 2) return `(${d}`;
  const numero = d.slice(2);
  const corte = d.length === 11 ? 5 : 4;
  return numero.length <= corte ? `(${d.slice(0, 2)}) ${numero}` : `(${d.slice(0, 2)}) ${numero.slice(0, corte)}-${numero.slice(corte)}`;
}

/** Para ler no painel: +55 (11) 98765-4321. O que não está no padrão (contatos antigos) aparece como chegou. */
export function telefoneParaLer(valor: string) {
  const d = valor.replace(/\D/g, '');
  if (/^55\d{10,11}$/.test(d) && !valor.trim().startsWith('(')) {
    const n = d.slice(2);
    const corte = n.length === 11 ? 7 : 6;
    return `+55 (${n.slice(0, 2)}) ${n.slice(2, corte)}-${n.slice(corte)}`;
  }
  return valor;
}
