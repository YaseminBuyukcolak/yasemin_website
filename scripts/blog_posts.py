"""Bilingual research notes, ordered by the period of the work they describe."""

from typing import NamedTuple


class ArticleCopy(NamedTuple):
    path: str
    title: str
    summary: str
    period: str
    body: str


class Article(NamedTuple):
    published: str
    en: ArticleCopy
    tr: ArticleCopy


ARTICLES = {
    "post-phd-graph-matchings": Article(
        "2026-12-12",
        en=ArticleCopy(
            "blog/phd-equimatchable-well-indumatched-graphs/",
            "My PhD research on equimatchable and well-indumatched graphs",
            "Three papers from my PhD research explore how different choices of edges can lead to matchings of the same size.",
            "Doctoral research · 2013–2022",
            """
<p>My PhD at Gebze Technical University began with a question about matchings. Pick edges one at a time, making sure no two share an endpoint. When you run out of edges you can add, does the size of your matching depend on which edge you picked first? In an <em>equimatchable graph</em>, every way of reaching that stopping point gives you a largest possible matching. I explored variations on this question with Didem Gözüpek and Sibel Özkan.</p>
<h2>Equimatchable graphs without triangles</h2>
<p>What can we say about the whole graph if it has no triangles? In <a href="https://doi.org/10.1002/jgt.22750">Triangle-Free Equimatchable Graphs</a>, we describe the families that have the equimatchable property. The paper shows how a rule about choosing edges constrains the shape of the whole graph.</p>
<h2>Equimatchable bipartite graphs</h2>
<p>In a bipartite graph, the vertices sit in two groups and edges run between the groups. In <a href="https://doi.org/10.7151/dmgt.2356">Equimatchable Bipartite Graphs</a>, we studied what happens to equimatchability when a single edge is removed. The paper uses that question to describe which bipartite graphs have the property.</p>
<h2>Well-indumatched pseudoforests</h2>
<p>In an induced matching, the chosen edges also have to keep their distance. No extra edge can join the endpoints of two different chosen edges. In <a href="https://doi.org/10.1016/j.dam.2024.09.018">Well-Indumatched Pseudoforests</a>, we describe when every induced matching that cannot be extended has the same size, for graphs whose connected pieces each contain at most one cycle.</p>
<p>I brought these three questions together in my doctoral thesis, <a href="https://hdl.handle.net/20.500.14854/1774">On Equimatchable Graphs and Well-Indumatched Graphs</a>.</p>
""",
        ),
        tr=ArticleCopy(
            "tr/blog/doktora-eslemeler-iyi-induklenmis-cizgeler/",
            "Doktora çalışmalarımda eşlemeler ve iyi indüklenmiş çizgeler",
            "Doktora çalışmalarımdan çıkan üç makalede, farklı kenar seçimlerinin ne zaman aynı büyüklükte eşlemeler verdiğine baktım.",
            "Doktora çalışmaları · 2013–2022",
            """
<p>Gebze Teknik Üniversitesi’ndeki doktora çalışmamda işe bir eşleme sorusuyla başladım. Ortak uçları olmayan kenarları birer birer seçtiğimizi düşünelim. Ekleyebileceğimiz kenar kalmadığında, elde ettiğimiz eşlemenin büyüklüğü ilk hangi kenarı seçtiğimize bağlı mı? <em>Equimatchable</em> çizgelerde hangi kenarla başlarsak başlayalım, ekleme yapamadığımız noktada mümkün olan en büyük eşlemelerden birine ulaşırız. Didem Gözüpek ve Sibel Özkan’la bu sorunun farklı biçimlerine baktık.</p>
<h2>Üçgensiz çizgelerde eşlemeler</h2>
<p>Bir çizgede üçgen olmaması, eşlemeler hakkında bize ne söyler? <a href="https://doi.org/10.1002/jgt.22750">Triangle-Free Equimatchable Graphs</a> makalemizde bu özelliğe sahip üçgensiz çizge ailelerini belirledik. Kenarları seçerken koyduğumuz bir kuralın, çizgenin bütün yapısını nasıl sınırlandırdığını bu çalışmada görebilirsiniz.</p>
<h2>İki parçalı çizgelerde eşlemeler</h2>
<p>İki parçalı çizgelerde köşeler iki gruba ayrılır ve kenarlar bu grupları birbirine bağlar. <a href="https://doi.org/10.7151/dmgt.2356">Equimatchable Bipartite Graphs</a> makalemizde bir kenarı silmenin eşleme özelliğini ne zaman değiştirdiğini inceledik. Bu sorudan yola çıkarak özelliğe sahip iki parçalı çizgeleri belirledik.</p>
<h2>İyi indüklenmiş sözde ormanlar</h2>
<p>İndüklenmiş eşlemede seçtiğimiz kenarlar biraz daha mesafeli durur. Farklı iki seçili kenarın uçlarını birbirine bağlayan başka bir kenar da bulunamaz. <a href="https://doi.org/10.1016/j.dam.2024.09.018">Well-Indumatched Pseudoforests</a> makalemizde, her bağlı bileşeninde en fazla bir döngü bulunan çizgelerde, genişletilemeyen indüklenmiş eşlemelerin ne zaman aynı büyüklükte olduğunu belirledik.</p>
<p>Bu üç soruyu <a href="https://hdl.handle.net/20.500.14854/1774">On Equimatchable Graphs and Well-Indumatched Graphs</a> başlıklı doktora tezimde bir araya getirdim.</p>
""",
        ),
    ),
    "post-properly-colored-hamiltonian-paths": Article(
        "2026-12-12",
        en=ArticleCopy(
            "blog/properly-colored-hamiltonian-paths/",
            "Properly colored Hamiltonian paths in edge-colored graphs",
            "In my completed TÜBİTAK 1002 project, we asked when a path can visit every vertex once while changing edge color at every step.",
            "TÜBİTAK 1002 · 2025–2026",
            """
<p>Imagine planning a walk that visits every point on a map exactly once. Give each road a color and make sure any two roads used in a row have different colors. One red road is fine. The next red road ruins the plan. That is the idea of a <em>properly colored Hamiltonian path</em>, the subject of my completed <a href="#project-124F435">TÜBİTAK 1002 project (124F435)</a>.</p>
<p>We worked with complete bipartite graphs. Think of two groups of points, where every point in one group is connected to every point in the other. Even with so many choices, the way colors are arranged can make the path possible or impossible.</p>
<h2>What we found</h2>
<ul>
  <li>In <a href="https://doi.org/10.15672/hujms.1797958">Properly Colored Hamiltonian Paths in 2-Edge-Colored Complete Bipartite Graphs</a>, I give a way to decide whether such a path exists and to find it when it does, for two colors and two groups of equal size.</li>
  <li>In <a href="https://doi.org/10.1016/j.dam.2026.06.014">our Discrete Applied Mathematics paper</a>, Fatih Yetgin and I show that excluding certain color patterns on four vertices is enough to guarantee a path in the balanced case. The paper also gives an algorithm to find one.</li>
  <li>In <a href="https://arxiv.org/abs/2611.38955">our arXiv preprint on edge-colored complete bipartite graphs</a>, we give examples showing how a conjecture can fail with just three colors. We also identify a class of colorings where the proposed criterion still works.</li>
</ul>
""",
        ),
        tr=ArticleCopy(
            "tr/blog/duzgun-renklendirilmis-hamilton-yollari/",
            "Kenar renkli çizgelerde düzgün renklendirilmiş Hamilton yolları",
            "Tamamlanan TÜBİTAK 1002 projemde, her köşeden bir kez geçen ve art arda farklı renklerde kenarlar kullanan yolları araştırdık.",
            "TÜBİTAK 1002 · 2025–2026",
            """
<p>Haritadaki her noktaya tam bir kez uğramak istediğimizi düşünelim. Her yolun bir rengi var. Art arda kullandığımız iki yolun rengi farklı olmalı. Bir kırmızı yol sorun değil. Arka arkaya iki kırmızı, planı bozuyor. Tamamlanan <a href="#project-124F435">TÜBİTAK 1002 projemin (124F435)</a> konusu olan <em>düzgün renklendirilmiş Hamilton yolu</em> fikri böyle.</p>
<p>Tam iki parçalı çizgelerle çalıştık. İki grup nokta düşünün. Bir gruptaki her nokta, diğer gruptaki bütün noktalara bağlı. Seçenek bu kadar bolken bile renklerin yerleşimi istediğimiz yolu bulup bulamayacağımızı belirliyor.</p>
<h2>Neler bulduk?</h2>
<ul>
  <li><a href="https://doi.org/10.15672/hujms.1797958">Properly Colored Hamiltonian Paths in 2-Edge-Colored Complete Bipartite Graphs</a> makalemde, gruplar eşit büyüklükte ve kenarlar iki renkle boyanmışken böyle bir yol olup olmadığını belirleyen ve varsa yolu bulan bir yöntem veriyorum.</li>
  <li><a href="https://doi.org/10.1016/j.dam.2026.06.014">Discrete Applied Mathematics makalemizde</a> Fatih Yetgin’le, iki grup eşit büyüklükteyken dört köşe üzerindeki bazı renk desenlerinin bulunmamasının düzgün renklendirilmiş bir Hamilton yolunu garanti ettiğini gösteriyoruz. Yolu bulan bir algoritma da veriyoruz.</li>
  <li><a href="https://arxiv.org/abs/2611.38955">Kenar renkli tam iki parçalı çizgeler üzerine arXiv ön baskımızda</a>, üç rengin bile bir sanıya karşı örnek vermeye yettiğini gösteriyoruz. Sanıdaki ölçütün hangi renklendirmelerde işe yaradığını da inceliyoruz.</li>
</ul>
""",
        ),
    ),
    "post-vertex-edge-domination-and-isolation": Article(
        "2026-12-12",
        en=ArticleCopy(
            "blog/vertex-edge-domination-and-isolation/",
            "Vertex–edge domination and isolation in graphs",
            "My TÜBİTAK 3501 project asks how a few carefully chosen vertices can cover edges or remove patterns from a graph.",
            "TÜBİTAK 3501 · 2026–2029",
            """
<p>Suppose you put sensors at a few intersections. Each sensor can watch the roads at its own intersection and at the intersections one step away. Where should the sensors go if you want to watch every road using as few sensors as possible? In graph theory, that is a <em>vertex–edge domination</em> question. <em>Isolation</em> asks what remains after we remove the chosen points and their immediate neighbours. I study both questions in my <a href="#project-126F284">TÜBİTAK 3501 Career project (126F284)</a>.</p>
<h2>Three questions we’ve worked on</h2>
<ul>
  <li>In <a href="https://arxiv.org/abs/2512.12231v2">Well-VE-Dominated Graphs</a>, I ask when every selection that covers all edges and contains no redundant vertex has the same size. The preprint describes some of the structures that make this possible.</li>
  <li>In <a href="https://arxiv.org/abs/2612.08962">Girth Bounds for Well-ve-Covered Graphs</a>, Kirsti Kuenzel and I study a related property with the extra condition that the chosen vertices are pairwise nonadjacent. We ask how long the shortest cycle in such a graph can be.</li>
  <li>In <a href="https://arxiv.org/abs/2611.39474"><i>K</i><sub>1,2</sub>-Isolation in Triangle-Free Cubic Graphs</a>, Fatih Yetgin and I study graphs with no triangles and three neighbours per vertex. We give tight bounds on how many vertices we need to choose so that after removing them and their neighbours, only isolated vertices and isolated edges remain.</li>
</ul>
<p>All three are available as arXiv preprints. They offer different ways into the project, depending on whether you’re curious about equal-sized choices, cycles or what survives after a deletion.</p>
""",
        ),
        tr=ArticleCopy(
            "tr/blog/kose-kenar-baskinligi-ve-yalitim/",
            "Çizgelerde köşe–kenar baskınlığı ve yalıtım",
            "TÜBİTAK 3501 projemde, az sayıda köşe seçerek hangi kenarlara erişebildiğimizi ve çizgede hangi yapıların kaldığını araştırıyorum.",
            "TÜBİTAK 3501 · 2026–2029",
            """
<p>Birkaç kavşağa sensör yerleştirdiğimizi düşünelim. Her sensör hem kendi kavşağındaki hem de bir adım ötedeki kavşaklara bağlanan yolları görebiliyor. Bütün yolları görebilmek için olabildiğince az sayıda sensörü nereye koymalıyız? Çizge kuramında bu bir <em>köşe–kenar baskınlığı</em> sorusu. <em>Yalıtım</em> ise seçtiğimiz köşeleri ve komşularını çıkardığımızda çizgede ne kaldığıyla ilgileniyor. <a href="#project-126F284">TÜBİTAK 3501 Kariyer projemde (126F284)</a> bu iki soruyu birlikte inceliyorum.</p>
<h2>Üzerinde çalıştığımız üç soru</h2>
<ul>
  <li><a href="https://arxiv.org/abs/2512.12231v2">Well-VE-Dominated Graphs</a> ön baskımda, bütün kenarlara erişen ve içinde gereksiz köşe bulunmayan her seçimin ne zaman aynı büyüklükte olduğunu soruyorum. Bu özelliğe sahip çizgelerin yapısına dair sonuçları çalışmada bulabilirsiniz.</li>
  <li><a href="https://arxiv.org/abs/2612.08962">Girth Bounds for Well-ve-Covered Graphs</a> ön baskımızda Kirsti Kuenzel’le buna yakın bir soruya bakıyoruz. Seçilen köşelerin birbirine komşu olmaması koşulunu ekliyoruz. Böyle çizgelerde en kısa döngü ne kadar uzun olabilir?</li>
  <li><a href="https://arxiv.org/abs/2611.39474"><i>K</i><sub>1,2</sub>-Isolation in Triangle-Free Cubic Graphs</a> ön baskımızda Fatih Yetgin’le, üçgen içermeyen ve her köşenin üç komşusu olduğu çizgeleri inceliyoruz. Seçilen köşeleri komşularıyla birlikte sildiğimizde yalnızca tek başına kalan köşeler ve kenarlar görmek için kaç köşe seçmemiz gerektiğine ilişkin keskin sınırlar veriyoruz.</li>
</ul>
<p>Üç çalışma da arXiv’de ön baskı olarak açık. İlginizi en çok eşit büyüklükteki seçimler, döngüler ya da silme işleminden geriye kalanlar çekiyorsa okumaya oradan başlayabilirsiniz.</p>
""",
        ),
    ),
    "post-partial-conflict-free-colouring": Article(
        "2026-12-12",
        en=ArticleCopy(
            "blog/partial-conflict-free-colouring/",
            "An introduction to partial conflict-free open-neighborhood coloring",
            "A short introduction to my TÜBİTAK 1002 project on giving every vertex a uniquely colored neighbor, even when some vertices are left uncolored.",
            "TÜBİTAK 1002 · Start date 15 December 2026",
            """
<p>Imagine that each person in a network wants to be able to pick out at least one of their neighbours by color. If exactly one of my neighbours is blue, blue works for me. If two are blue, I need another color that occurs just once among my neighbours. That is the idea of <em>conflict-free open-neighborhood coloring</em>. In the partial version, some vertices can remain uncolored. They still need a uniquely colored neighbour of their own.</p>
<p>In my <a href="#project-126F399">TÜBİTAK 1002 project (126F399)</a>, which has a start date of 15 December 2026, I’ll look at the question for convex bipartite graphs. I want to see how the ordering of neighbours in these graphs can help us decide which vertices to color and how many colors are needed.</p>
""",
        ),
        tr=ArticleCopy(
            "tr/blog/kismi-catismasiz-acik-komsuluk-renklendirmesi/",
            "Kısmi çatışmasız açık komşuluk renklendirmesine giriş",
            "Bazı köşeler boyanmadan kaldığında bile her köşeye ayırt edilebilir bir komşu bulma fikri, TÜBİTAK 1002 projemin çıkış noktası.",
            "TÜBİTAK 1002 · Başlangıç 15 Aralık 2026",
            """
<p>Bir ağda herkesin en az bir komşusunu renginden ayırt etmek istediğini düşünelim. Komşularımdan yalnızca biri maviyse onu bulabilirim. İki mavi komşum varsa komşularım arasında yalnızca bir kez görünen başka bir renk lazım. <em>Çatışmasız açık komşuluk renklendirmesi</em> bu fikirden yola çıkıyor. Kısmi sürümde bazı köşeler boyanmadan kalabiliyor. Boyanmayan köşelerin de rengiyle ayırt edebildiği bir komşusu olmalı.</p>
<p>Başlangıç tarihi 15 Aralık 2026 olan <a href="#project-126F399">TÜBİTAK 1002 projemde (126F399)</a> bu soruyu konveks iki parçalı çizgelerde ele alacağım. Komşuların belli bir sıraya dizilebilmesi, hangi köşeleri boyayacağımıza ve kaç rengin yeteceğine karar verirken işimize yarayabilir mi? Başlangıçta bakacağım soru bu.</p>
""",
        ),
    ),
}
