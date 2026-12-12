"""Mídia de terceiros nas páginas de cultura (vídeos incorporados e imagens copiadas de outros sites).

Manifesto: cada imagem hospedada em static/img/cultura/<chave>.webp tem aqui a origem (página e arquivo),
o dono ou autor e a licença declarada na origem. Para tirar uma imagem do ar: apague a linha em IMAGENS e o
arquivo .webp; o build falha se sobrar um token {{xi:chave}} sem imagem ou um .webp sem linha no manifesto.
Política (29/11/2026): pode hospedar cópias de imagens de outros sites (até ~1200 px, WebP), com
crédito e link para a origem; vídeos só por incorporação oficial (youtube-nocookie, player.bilibili.com).
Remoção a pedido: contato@vassoura.com.br.
"""

WM = 'https://commons.wikimedia.org/wiki/File:'
ENWP = 'https://en.wikipedia.org/wiki/File:'

# chave -> dict(fonte=página de origem, arquivo=URL do arquivo original, dono=autor/dono, licenca=licença declarada na origem)
IMAGENS = {
 'champion-des-dames-1451': dict(fonte=WM + 'Champion_des_dames_Vaudoises.JPG', arquivo='https://upload.wikimedia.org/wikipedia/commons/e/e5/Champion_des_dames_Vaudoises.JPG',
     dono='Martin Le Franc, Le Champion des Dames (1451), iluminura', licenca='Domínio público', site='Wikimedia Commons'),
 'goya-linda-maestra-1799': dict(fonte=WM + "Plate_68_'Los_Caprichos'-_Pretty_teacher!_(Linda_maestra!)_MET_DP817124.jpg", arquivo='https://upload.wikimedia.org/wikipedia/commons/4/4f/Plate_68_%27Los_Caprichos%27-_Pretty_teacher%21_%28Linda_maestra%21%29_MET_DP817124.jpg',
     dono='Francisco de Goya, Los Caprichos nº 68 (1799), The Metropolitan Museum of Art', licenca='CC0 (domínio público)', site='Wikimedia Commons'),
 'haxan-1922': dict(fonte=WM + 'H%C3%A4xan_(1922_film)_-_Recreating_the_Middle_Ages.jpg', arquivo='https://upload.wikimedia.org/wikipedia/commons/6/68/H%C3%A4xan_%281922_film%29_-_Recreating_the_Middle_Ages.jpg',
     dono='Svensk Filmindustri, Häxan (1922), via Danish Film Institute', licenca='CC0 (domínio público)', site='Wikimedia Commons'),
 'melies-carabosse-1906': dict(fonte=WM + 'F%C3%A9e_Carabosse_d%C3%A9cor.jpg', arquivo='https://upload.wikimedia.org/wikipedia/commons/7/7e/F%C3%A9e_Carabosse_d%C3%A9cor.jpg',
     dono='Georges Méliès, desenho de cenário (1906)', licenca='Domínio público', site='Wikimedia Commons'),
 'starewitch-noite-de-natal-1913': dict(fonte=WM + 'The_Night_Before_Christmas_1913_-_Ladislas_Starewitch.png', arquivo='https://upload.wikimedia.org/wikipedia/commons/4/40/The_Night_Before_Christmas_1913_-_Ladislas_Starewitch.png',
     dono='Ladislas Starewitch, A Noite de Natal (1913), fotograma', licenca='Domínio público', site='Wikimedia Commons'),
 'zauberlehrling-barth-1882': dict(fonte=WM + 'Tovenaarsleerling_S_Barth.png', arquivo='https://upload.wikimedia.org/wikipedia/commons/0/05/Tovenaarsleerling_S_Barth.png',
     dono='Ferdinand Barth, ilustração de Der Zauberlehrling em Goethe\'s Werke (1882)', licenca='Domínio público', site='Wikimedia Commons'),
 'oz-margaret-hamilton-1939': dict(fonte=WM + 'The_Wizard_of_Oz_Margaret_Hamilton_1939_No_1.jpg', arquivo='https://upload.wikimedia.org/wikipedia/commons/3/30/The_Wizard_of_Oz_Margaret_Hamilton_1939_No_1.jpg',
     dono='Foto de divulgação da MGM (1939)', licenca='Domínio público (divulgação sem aviso de copyright)', site='Wikimedia Commons'),
 'cartao-halloween-tuck-1908': dict(fonte=WM + "%22Hallowe'en.%22_(A_Witch_riding_a_broomstick_with_a_black_cat).jpg", arquivo='https://upload.wikimedia.org/wikipedia/commons/e/ea/%22Hallowe%27en.%22_%28A_Witch_riding_a_broomstick_with_a_black_cat%29.jpg',
     dono='Raphael Tuck & Sons, cartão-postal (c. 1908), Missouri History Museum', licenca='Domínio público', site='Wikimedia Commons'),
 'beard-witches-ride-1870': dict(fonte=WM + "'The_Witches'_Ride'_by_William_Holbrook_Beard,_1870.jpg", arquivo='https://upload.wikimedia.org/wikipedia/commons/f/f4/%27The_Witches%27_Ride%27_by_William_Holbrook_Beard%2C_1870.jpg',
     dono='William Holbrook Beard, The Witches\' Ride (1870), carvão sobre papel', licenca='Domínio público', site='Wikimedia Commons'),
 'castelo-ra-tim-bum-maquete': dict(fonte=WM + 'Castelo_R%C3%A1-Tim-Bum.jpg', arquivo='https://upload.wikimedia.org/wikipedia/commons/c/c8/Castelo_R%C3%A1-Tim-Bum.jpg',
     dono='Maquete de Silvio Galvão; foto enviada por PixelStrass', licenca='CC BY 4.0', site='Wikimedia Commons'),
 'nimbus-2000-replica': dict(fonte=WM + 'Nimbus_2000.jpg', arquivo='https://upload.wikimedia.org/wikipedia/commons/c/c4/Nimbus_2000.jpg',
     dono='Emiliet', licenca='CC BY-SA 3.0', site='Wikimedia Commons'),
 'quadribol-hyde-park': dict(fonte=WM + 'Quidditch_match_in_Hyde_Park.jpg', arquivo='https://upload.wikimedia.org/wikipedia/commons/f/f4/Quidditch_match_in_Hyde_Park.jpg',
     dono='Sheila Thomson', licenca='CC BY 2.0', site='Wikimedia Commons'),
 'fantasia-1940-cartaz': dict(fonte=ENWP + 'Fantasia1940.jpg', arquivo='https://upload.wikimedia.org/wikipedia/en/6/6b/Fantasia1940.jpg',
     dono='Walt Disney Productions / RKO, cartaz de Fantasia (1940)', licenca='© dos donos; reproduzido com crédito', site='Wikipedia (en)'),
 'bedknobs-1971-cartaz': dict(fonte=ENWP + 'Bedknobs_and_Broomsticks_poster.jpg', arquivo='https://upload.wikimedia.org/wikipedia/en/6/64/Bedknobs_and_Broomsticks_poster.jpg',
     dono='Walt Disney Productions, cartaz de Se Minha Cama Voasse (1971)', licenca='© dos donos; reproduzido com crédito', site='Wikipedia (en)'),
 'hocus-pocus-1993-cartaz': dict(fonte=ENWP + 'Hocuspocusposter.jpg', arquivo='https://upload.wikimedia.org/wikipedia/en/c/c9/Hocuspocusposter.jpg',
     dono='Walt Disney Pictures / Buena Vista, cartaz de Abracadabra (1993)', licenca='© dos donos; reproduzido com crédito', site='Wikipedia (en)'),
 'little-witch-academia-capa': dict(fonte=ENWP + 'Littlewitchacademiacover.jpeg', arquivo='https://upload.wikimedia.org/wikipedia/en/7/73/Littlewitchacademiacover.jpeg',
     dono='Trigger / Little Witch Academia Committee', licenca='© dos donos; reproduzido com crédito', site='Wikipedia (en)'),
 'trick-or-treat-1952-cartaz': dict(fonte=ENWP + 'Trick_or_Treat_(1952).jpg', arquivo='https://upload.wikimedia.org/wikipedia/en/4/4f/Trick_or_Treat_%281952%29.jpg',
     dono='Walt Disney Productions / RKO, cartaz de Trick or Treat (1952)', licenca='© dos donos; reproduzido com crédito', site='Wikipedia (en)'),
 'kiki-ghibli-voo': dict(fonte='https://www.ghibli.jp/works/majo/', arquivo='https://www.ghibli.jp/gallery/majo011.jpg',
     dono='© 1989 角野栄子・Studio Ghibli・N (Eiko Kadono)', licenca='Imagem oficial distribuída pelo Studio Ghibli para uso livre "dentro do bom senso"', site='Studio Ghibli'),
 'fifi-bela-e-a-fera': dict(fonte='https://disney.fandom.com/wiki/File:Profile_-_Fifi.png', arquivo='https://static.wikia.nocookie.net/disney/images/d/d9/Profile_-_Fifi.png',
     dono='© Disney, A Bela e a Fera (1991)', licenca='© dos donos; reproduzido com crédito', site='Disney Wiki (Fandom)'),
 'duende-verde-vassoura-1964': dict(fonte='https://marvel.fandom.com/wiki/File:Norman_Osborn_(Earth-616)_from_Amazing_Spider-Man_Vol_1_14_0001.jpg', arquivo='https://static.wikia.nocookie.net/marveldatabase/images/2/2a/Norman_Osborn_%28Earth-616%29_from_Amazing_Spider-Man_Vol_1_14_0001.jpg',
     dono='© Marvel, The Amazing Spider-Man nº 14 (1964), arte de Steve Ditko', licenca='© dos donos; reproduzido com crédito', site='Marvel Database (Fandom)'),
 'simpsons-easy-bake-coven': dict(fonte='https://simpsons.fandom.com/wiki/File:Easy-Bake_Coven.png', arquivo='https://static.wikia.nocookie.net/simpsons/images/8/8e/Easy-Bake_Coven.png',
     dono='© 20th Television / Fox, Os Simpsons, "Easy-Bake Coven" (1997)', licenca='© dos donos; reproduzido com crédito', site='Simpsons Wiki (Fandom)'),
 'futurama-wizzin-scruffy': dict(fonte='https://futurama.fandom.com/wiki/File:Anthology_of_Interest_II_(Main_Episode_-_Wizzin%27)_-_33.png', arquivo='https://static.wikia.nocookie.net/enfuturama/images/b/b5/Anthology_of_Interest_II_%28Main_Episode_-_Wizzin%27%29_-_33.png',
     dono='© 20th Television, Futurama, "Anthology of Interest II" (2002)', licenca='© dos donos; reproduzido com crédito', site='Futurama Wiki (Fandom)'),
 'shrek-bruxas-vassoura': dict(fonte='https://shrek.fandom.com/wiki/File:Shrek_forever_after_witches_pumpkin_flying_broom.jpg', arquivo='https://static.wikia.nocookie.net/shrek/images/f/f8/Shrek_forever_after_witches_pumpkin_flying_broom.jpg',
     dono='© DreamWorks Animation, Shrek para Sempre (2010)', licenca='© dos donos; reproduzido com crédito', site='Shrek Wiki (Fandom)'),
}

# vídeos: chave -> dict(tipo='yt'|'bili', id, titulo, canal). A capa (static/img/cultura/v-<tipo>-<id>.webp) é uma cópia
# da miniatura oficial da plataforma; o iframe só carrega quando a pessoa toca.
VIDEOS = {
 'melies-1906': dict(tipo='yt', id='Tp_NcTAPNdk', titulo='La Fée Carabosse ou le Poignard fatal (Méliès, 1906), filme completo', canal='chudcel99'),
 'starewitch-1913': dict(tipo='yt', id='m5O_Qh2H0NU', titulo='A Noite de Natal (Starewitch, 1913), filme completo', canal='Películas Mudas / Silent cinema'),
 'haxan-1922': dict(tipo='bili', id='BV1ju4y1q7wW', titulo='Häxan (1922), filme completo, legendas em chinês', canal='夏末TnT-纪实影像录 (Bilibili)'),
 'oz-bruxa': dict(tipo='yt', id='D0eLr_sjaYQ', titulo='O Mágico de Oz: as cenas da Bruxa Má do Oeste', canal='Warner Bros. Entertainment'),
 'fantasia-trailer': dict(tipo='yt', id='akQLCNOxYOI', titulo='Fantasia: trailer original de 1940', canal='The Disney Archives'),
 'bedknobs-trailer': dict(tipo='yt', id='_v9ZPkk1Kq4', titulo='Se Minha Cama Voasse: trailer de 1971', canal='Animation Compendia'),
 'kiki-gkids': dict(tipo='yt', id='t6-fT0hjTvc', titulo='O Serviço de Entregas da Kiki: trailer oficial', canal='GKIDS Films'),
 'kiki-bili': dict(tipo='bili', id='BV1mo4y1Y7u8', titulo='O Serviço de Entregas da Kiki: trailer do relançamento em Taiwan', canal='夏日幻听MCE (Bilibili)'),
 'hocus-trailer': dict(tipo='yt', id='F4e6YQFrt1s', titulo='Abracadabra (1993): trailer', canal='Rotten Tomatoes Classic Trailers'),
 'castelo-morgana': dict(tipo='yt', id='JouIdZeb6uI', titulo='Morgana, Castelo Rá-Tim-Bum', canal='Castelo Rá-Tim-Bum'),
 'potter-quadribol': dict(tipo='yt', id='x7exCL8vc_c', titulo='Harry vence a primeira partida de quadribol (A Pedra Filosofal)', canal='Harry Potter (Wizarding World)'),
 'agatha-trailer': dict(tipo='yt', id='R9pXbNz6Vbw', titulo='Agatha Desde Sempre: trailer oficial', canal='Marvel Entertainment'),
 'simpsons-coven': dict(tipo='yt', id='wAKYM_BFVZM', titulo='The First Halloween (Easy-Bake Coven), Os Simpsons', canal='Simpsons Clips'),
 'wicked-voo': dict(tipo='yt', id='3mPq5ae03SA', titulo='Wicked: Cynthia Erivo sobre voo, dublês e canto', canal='Wicked Movie'),
 'feiticeira-abertura': dict(tipo='yt', id='dpb4YAAo4Tk', titulo='A Feiticeira (Bewitched): abertura', canal='Steven'),
 'room-broom-trailer': dict(tipo='yt', id='fzYgfuycWWw', titulo='Room on the Broom: trailer oficial', canal='Magic Light Pictures'),
 'lwa-pv': dict(tipo='yt', id='pgz2bMz-Zz8', titulo='Little Witch Academia (TV): trailer oficial', canal='TOHO animation'),
 'mary-trailer': dict(tipo='yt', id='9P883TzxWuQ', titulo='Mary e a Flor da Feiticeira: trailer oficial', canal='Studio Ponoc'),
 'molejo-vassoura': dict(tipo='yt', id='j77Hbhvcu5w', titulo='Molejo, Dança da Vassoura', canal='Grupo Molejo'),
 'balao-bruxinha': dict(tipo='yt', id='5HC_JbS4FCs', titulo='A Turma do Balão Mágico, Bruxinha', canal='balaomagicoVEVO'),
 'janio-jingle': dict(tipo='yt', id='LLV3Nu56Erk', titulo='Varre, varre, vassourinha: jingle de Jânio Quadros (1960)', canal='Fundo Eleitoral'),
 'nobrega-vassourinhas': dict(tipo='yt', id='3fgBK4djOpE', titulo='Antonio Nóbrega, Vassourinhas', canal='Antonio Nobrega - Topic'),
 'moraes-vassourinha': dict(tipo='yt', id='v1HyVR-hulw', titulo='Moraes Moreira, Vassourinha Elétrica', canal='Moraes Moreira - Topic'),
 'ary-lobo-baiao': dict(tipo='yt', id='BBHjsgKr_Lg', titulo='Ary Lobo, Baião da Vassoura', canal='Ary Lobo - Topic'),
 'nelson-cordao': dict(tipo='yt', id='Kx0QqDt3OS8', titulo='Nelson Ferreira, Cordão da Vassourinha', canal='Sonocom Gravações e Edições Musicais'),
 'eduardo-vassourinha': dict(tipo='yt', id='1-2OaNTSyjc', titulo='Risoleta e Eduardo das Neves, A Vassourinha (1913)', canal='Som em Bom Tom'),
}

# Catálogo /cultura (content/cultura/catalogo.json): as mesmas regras, chaves com prefixo "cat-".
import json as _json, os as _os
_CAT = _json.load(open(_os.path.join(_os.path.dirname(__file__), 'cultura', 'catalogo.json')))
IMAGENS.update(_CAT['imagens'])
VIDEOS.update(_CAT['videos'])
