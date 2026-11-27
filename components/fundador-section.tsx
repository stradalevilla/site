import Image from 'next/image';
import { DecorativeGraphic } from '@/components/decorative-graphic';
import { DivisorCapitulo } from '@/components/divisor-capitulo';
import { BlocoPedroCosta } from '@/components/bloco-pedro-costa';

/**
 * O fundador e os stakeholders: o divisor de capítulo navy e, logo abaixo, o
 * container branco com Pedro Costa, a Stradale Inc. e Marcello Romero.
 *
 * Veio inteiro da página /villa-stradale. O divisor mora dentro deste
 * componente de propósito: os dois estão amarrados pelos avanços — a faixa
 * recebe 112px do bloco de cima e reserva 224px para este container descer
 * sobre ela, e separar um do outro quebraria a conta.
 *
 * Vive em dois lugares: na home, encaixado entre a arte da casa-clube e a faixa
 * da represa, e sozinho em /quem-somos. As duas props acertam os avanços para
 * cada caso, já que fora da home não há faixa nenhuma para avançar.
 *
 * Copy: book de vendas do cliente (V12), p34 e p35.
 */

export function FundadorSection({
  /** um container desce sobre o topo da faixa azul (é o caso da home) */
  avancoAcima = 'normal',
  /** o container branco desce sobre uma faixa logo abaixo (idem) */
  avancaNaFaixaAbaixo = true,
  /** a seção abre a página, como em Quem somos: o título dela é o h1 */
  tituloPrincipal = false,
}: {
  avancoAcima?: 'nenhum' | 'normal';
  avancaNaFaixaAbaixo?: boolean;
  tituloPrincipal?: boolean;
} = {}) {
  return (
    <>
        {/* ================= STAKEHOLDERS ================= */}
        <DivisorCapitulo
          id="stakeholders"
          avancoAcima={avancoAcima}
          tituloPrincipal={tituloPrincipal}
          avancoDoProximo="grande"
          rotulo="Fundador"
          titulo={
            <>
              “Primeiro foi um sonho;
              <br />
              por acaso, virou empreendimento.”
            </>
          }
          frase="Pedro Costa · Fundador"
        />

        {/* O container avança bem mais sobre a faixa azul que os outros do
            site: 224px no desktop, contra os 112px das demais sobreposições.
            Embaixo ele desce os 112px de sempre, sobre a faixa da represa. */}
        <section
          className={`relative z-10 -mt-20 overflow-hidden md:-mt-40 lg:-mt-56 ${
            avancaNaFaixaAbaixo ? '-mb-16 md:-mb-24 lg:-mb-28' : ''
          }`}
        >
          <div className="container relative z-10 mx-auto px-4 md:px-8">
            <div className="relative bg-white px-4 py-4 md:px-12 md:py-16 lg:px-16">
              <div className="relative z-10">
                <div className="relative">
                  <div className="pointer-events-none absolute inset-0 z-50 border-2 border-[#D07748]/50" />

                  <BlocoPedroCosta />

                  {/* Stradale Inc. e comercialização — book p35 */}
                  <div className="relative bg-[#0a1929] px-4 py-16 md:-mx-12 md:px-24 md:py-20 lg:-mx-16 lg:px-32">
                    <div className="max-w-3xl text-white md:mb-16">
                      <div className="mb-6 flex justify-center md:justify-start">
                        <Image
                          src="/logos/Icone-VillaStradale claro.svg"
                          alt="Villa Stradale"
                          data-surgir="subir"
                          width={64}
                          height={40}
                          className="h-9 w-auto md:h-10"
                        />
                      </div>
                      <span data-surgir="subir" className="mb-6 block font-heading text-sm font-thin uppercase italic tracking-[0.35em] text-[#D07748] md:text-base">
                        Realização e incorporação
                      </span>
                      <h3 data-surgir="subir" className="mb-8 font-heading text-2xl font-light uppercase italic leading-tight md:text-3xl lg:text-4xl">
                        Stradale Inc.
                      </h3>
                      <div className="space-y-5">
                        <p data-surgir="subir" className="font-body text-sm leading-relaxed text-white/80 md:text-base">
                          A Stradale Inc. nasceu em 2019 para ocupar um espaço muito específico no
                          mercado imobiliário: criar projetos de segunda residência com a mesma
                          precisão, cuidado e sofisticação de uma marca de luxo. Cada
                          empreendimento nasce de um processo profundo de curadoria. Plantas,
                          percursos, paisagem, serviços e experiências seguem um único critério:
                          fazer sentido para quem escolhe viver ali e consolidar um legado familiar
                          que atravessa gerações.
                        </p>
                        <p data-surgir="subir" className="font-body text-sm leading-relaxed text-white/80 md:text-base">
                          A lógica é boutique, guiada por escassez planejada, comunidade por
                          afinidade e pertencimento real. Cada projeto surge como edição limitada,
                          com número restrito de unidades e desenho arquitetônico integrado ao
                          território, para criar um círculo de proprietários que compartilham
                          valores, visão de mundo e estilo de vida, sempre em escala humana.
                        </p>
                        <p data-surgir="subir" className="font-body text-sm leading-relaxed text-white/80 md:text-base">
                          Villa Stradale Península, em Piracaia, representa o primeiro manifesto
                          dessa visão.
                        </p>
                      </div>
                    </div>

                  </div>

                  {/* Marcello */}
                  <div className="px-4 pb-16 pt-16 md:px-12 md:pb-20 md:pt-20 lg:px-16 lg:pt-24">
                    <div className="grid grid-cols-1 items-center gap-10 lg:grid-cols-2 lg:gap-16">
                      <div>
                        <span data-surgir="subir" className="mb-6 block font-heading text-sm font-thin uppercase italic tracking-[0.3em] text-[#D07748] md:text-base">
                          Comercialização
                        </span>
                        <h3 data-surgir="subir" className="mb-8 font-heading text-2xl font-light uppercase italic leading-snug text-navy md:text-3xl lg:text-4xl">
                          Marcello Romero
                        </h3>
                        <div className="max-w-md space-y-5">
                          <p data-surgir="subir" className="font-body text-sm leading-relaxed text-gray-700 md:text-base">
                            Marcello Romero é CEO da Bossa Nova Sotheby’s International Realty, a
                            casa que está à frente da comercialização do Villa Stradale.
                          </p>
                          <p data-surgir="subir" className="font-body text-sm leading-relaxed text-gray-700 md:text-base">
                            Com Pedro Costa, Greg Bousquet e Orsini, participou do desenho do projeto
                            a oito mãos. Os lotes foram desenhados para que cada proprietário tivesse
                            uma vista privilegiada da represa, com o máximo aproveitamento do sol e
                            da privacidade.
                          </p>
                        </div>
                      </div>

                      <div className="relative w-full border border-[#D07748]/40 p-5">
                        <div data-surgir="imagem" className="relative h-[280px] md:h-[360px] lg:h-[400px]">
                          <Image
                            src="/images/pessoas/marcello-romero.jpg"
                            alt="Marcello Romero, CEO da Bossa Nova Sotheby’s International Realty"
                            fill
                            className="object-cover"
                            sizes="(max-width: 1024px) 100vw, 50vw"
                          />
                        </div>
                        <DecorativeGraphic
                          position="right"
                          className="right-0 top-1/2 z-20 -translate-y-1/2 translate-x-4 md:translate-x-12 lg:translate-x-16"
                        />
                      </div>
                    </div>
                  </div>

                </div>
              </div>
            </div>
          </div>
        </section>
    </>
  );
}
