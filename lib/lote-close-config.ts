import type { JanelaClose } from '@/components/lote-close';

/**
 * Janela do close de cada lote (coordenadas do canvas da implantação
 * 1822x1015) e o recorte em alta do render que cobre exatamente essa janela.
 *
 * As janelas saíram de gera-closes.js a partir dos contornos ajustados no
 * Supabase: o lote ocupa ~62% da altura (ou ~80% da largura) de um quadro 16:9.
 * Os recortes (-nov26) vêm do masterplan novo de nov/2026, a 4,3 pixels por
 * unidade do canvas, gerados por scripts/masterplan-lotes.py.
 */
export const janelasClose: Record<number, JanelaClose> = {
  1: { x: 1225.1, y: 566, w: 393, h: 221, imagem: '/images/lotes-close/lote-01-nov26.jpg' },
  2: { x: 1192.6, y: 545.5, w: 370, h: 208, imagem: '/images/lotes-close/lote-02-nov26.jpg' },
  3: { x: 1157, y: 532.2, w: 344, h: 194, imagem: '/images/lotes-close/lote-03-nov26.jpg' },
  4: { x: 1114.1, y: 520.8, w: 330, h: 185, imagem: '/images/lotes-close/lote-04-nov26.jpg' },
  5: { x: 1049.7, y: 518.5, w: 333, h: 187, imagem: '/images/lotes-close/lote-05-nov26.jpg' },
  6: { x: 969.4, y: 512.9, w: 384, h: 216, imagem: '/images/lotes-close/lote-06-nov26.jpg' },
  7: { x: 903.7, y: 516.9, w: 376, h: 211, imagem: '/images/lotes-close/lote-07-nov26.jpg' },
  8: { x: 873.8, y: 532.7, w: 292, h: 165, imagem: '/images/lotes-close/lote-08-nov26.jpg' },
  9: { x: 840.7, y: 544.6, w: 247, h: 139, imagem: '/images/lotes-close/lote-09-nov26.jpg' },
  10: { x: 772.5, y: 549.1, w: 261, h: 147, imagem: '/images/lotes-close/lote-10-nov26.jpg' },
  11: { x: 692.3, y: 554.4, w: 295, h: 166, imagem: '/images/lotes-close/lote-11-nov26.jpg' },
  12: { x: 1137.5, y: 466.3, w: 175, h: 98, imagem: '/images/lotes-close/lote-12-nov26.jpg' },
  13: { x: 1036, y: 466.6, w: 172, h: 97, imagem: '/images/lotes-close/lote-13-nov26.jpg' },
  14: { x: 946.5, y: 464.2, w: 195, h: 110, imagem: '/images/lotes-close/lote-14-nov26.jpg' },
  15: { x: 867.3, y: 461.6, w: 209, h: 118, imagem: '/images/lotes-close/lote-15-nov26.jpg' },
  16: { x: 786.4, y: 457.9, w: 235, h: 132, imagem: '/images/lotes-close/lote-16-nov26.jpg' },
  17: { x: 713.8, y: 456.3, w: 249, h: 140, imagem: '/images/lotes-close/lote-17-nov26.jpg' },
  18: { x: 647.5, y: 452.4, w: 258, h: 145, imagem: '/images/lotes-close/lote-18-nov26.jpg' },
  19: { x: 592.9, y: 453.2, w: 232, h: 131, imagem: '/images/lotes-close/lote-19-nov26.jpg' },
  20: { x: 482.8, y: 387.3, w: 315, h: 177, imagem: '/images/lotes-close/lote-20-nov26.jpg' },
  21: { x: 593.9, y: 374.2, w: 232, h: 131, imagem: '/images/lotes-close/lote-21-nov26.jpg' },
  22: { x: 655.1, y: 372, w: 244, h: 137, imagem: '/images/lotes-close/lote-22-nov26.jpg' },
  23: { x: 718.6, y: 374.3, w: 241, h: 135, imagem: '/images/lotes-close/lote-23-nov26.jpg' },
  24: { x: 789.3, y: 380.5, w: 229, h: 129, imagem: '/images/lotes-close/lote-24-nov26.jpg' },
  25: { x: 865.5, y: 388, w: 215, h: 121, imagem: '/images/lotes-close/lote-25-nov26.jpg' },
  26: { x: 944.1, y: 394.5, w: 201, h: 113, imagem: '/images/lotes-close/lote-26-nov26.jpg' },
  27: { x: 1029.8, y: 400.1, w: 186, h: 105, imagem: '/images/lotes-close/lote-27-nov26.jpg' },
  28: { x: 1134, y: 407.3, w: 175, h: 98, imagem: '/images/lotes-close/lote-28-nov26.jpg' },
  29: { x: 436.6, y: 466.8, w: 264, h: 148, imagem: '/images/lotes-close/lote-29-nov26.jpg' },
  30: { x: 236.5, y: 514.3, w: 390, h: 219, imagem: '/images/lotes-close/lote-30-nov26.jpg' },
  31: { x: 1099.8, y: 321.6, w: 209, h: 118, imagem: '/images/lotes-close/lote-31-nov26.jpg' },
  32: { x: 1015.7, y: 308.1, w: 224, h: 126, imagem: '/images/lotes-close/lote-32-nov26.jpg' },
  33: { x: 939.6, y: 295.3, w: 241, h: 135, imagem: '/images/lotes-close/lote-33-nov26.jpg' },
  34: { x: 859.5, y: 272, w: 281, h: 158, imagem: '/images/lotes-close/lote-34-nov26.jpg' },
  35: { x: 787.4, y: 251, w: 318, h: 179, imagem: '/images/lotes-close/lote-35-nov26.jpg' },
  36: { x: 711.9, y: 226.4, w: 361, h: 203, imagem: '/images/lotes-close/lote-36-nov26.jpg' },
  37: { x: 637.2, y: 204.7, w: 396, h: 223, imagem: '/images/lotes-close/lote-37-nov26.jpg' },
  38: { x: 572.8, y: 200.1, w: 401, h: 226, imagem: '/images/lotes-close/lote-38-nov26.jpg' },
  39: { x: 507.2, y: 198.3, w: 419, h: 235, imagem: '/images/lotes-close/lote-39-nov26.jpg' },
  40: { x: 456.5, y: 214.9, w: 413, h: 232, imagem: '/images/lotes-close/lote-40-nov26.jpg' },
  41: { x: 411.4, y: 239.5, w: 407, h: 229, imagem: '/images/lotes-close/lote-41-nov26.jpg' },
  42: { x: 378.1, y: 274, w: 393, h: 221, imagem: '/images/lotes-close/lote-42-nov26.jpg' },
  43: { x: 335.3, y: 302.1, w: 401, h: 226, imagem: '/images/lotes-close/lote-43-nov26.jpg' },
  44: { x: 299.6, y: 354.2, w: 373, h: 210, imagem: '/images/lotes-close/lote-44-nov26.jpg' },
  45: { x: 268.1, y: 384.5, w: 370, h: 208, imagem: '/images/lotes-close/lote-45-nov26.jpg' },
  46: { x: 227.6, y: 411.2, w: 373, h: 210, imagem: '/images/lotes-close/lote-46-nov26.jpg' },
  47: { x: 173.3, y: 439.5, w: 378, h: 213, imagem: '/images/lotes-close/lote-47-nov26.jpg' },
  48: { x: 117.3, y: 480.3, w: 315, h: 177, imagem: '/images/lotes-close/lote-48-nov26.jpg' },
  49: { x: 128, y: 575.4, w: 258, h: 145, imagem: '/images/lotes-close/lote-49-nov26.jpg' },
  50: { x: 112.4, y: 602.5, w: 341, h: 192, imagem: '/images/lotes-close/lote-50-nov26.jpg' },
  51: { x: 154.7, y: 640, w: 356, h: 200, imagem: '/images/lotes-close/lote-51-nov26.jpg' },
  52: { x: 268, y: 663.8, w: 301, h: 169, imagem: '/images/lotes-close/lote-52-nov26.jpg' },
};
