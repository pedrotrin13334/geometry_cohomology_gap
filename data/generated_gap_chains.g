LoadPackage("fr");;
LoadPackage("geometry_cohomology_gap");;
outfile := "/home/pedro/Documents/code/geometry_cohomology_gap/data/gap_maximal_chains_raw.tsv";;
outstream := OutputTextFile(outfile, false);;
tasks := [
  rec(pid:=505, name:="a2t_04519ae175", fam:="automata2t", n:=1, expected:=6, trans:=[[1,1,1],[2,1,1]], outs:=[(1,2,3),(2,3)], isp:=false),
  rec(pid:=505, name:="a2t_04519ae175", fam:="automata2t", n:=2, expected:=648, trans:=[[1,1,1],[2,1,1]], outs:=[(1,2,3),(2,3)], isp:=false),
  rec(pid:=511, name:="a2t_0692245f3f", fam:="automata2t", n:=1, expected:=2, trans:=[[1,2,1],[1,1,1]], outs:=[(),(2,3)], isp:=true),
  rec(pid:=523, name:="a2t_06f2a7088a", fam:="automata2t", n:=1, expected:=2, trans:=[[1,2,1],[2,1,1]], outs:=[(2,3),()], isp:=true),
  rec(pid:=528, name:="a2t_099bd0649e", fam:="automata2t", n:=1, expected:=6, trans:=[[2,1,1],[2,1,1]], outs:=[(1,2,3),(2,3)], isp:=false),
  rec(pid:=528, name:="a2t_099bd0649e", fam:="automata2t", n:=2, expected:=108, trans:=[[2,1,1],[2,1,1]], outs:=[(1,2,3),(2,3)], isp:=false),
  rec(pid:=533, name:="a2t_0a03c6c6c6", fam:="automata2t", n:=1, expected:=6, trans:=[[1,1,1],[2,2,1]], outs:=[(1,3,2),(2,3)], isp:=false),
  rec(pid:=533, name:="a2t_0a03c6c6c6", fam:="automata2t", n:=2, expected:=24, trans:=[[1,1,1],[2,2,1]], outs:=[(1,3,2),(2,3)], isp:=false),
  rec(pid:=533, name:="a2t_0a03c6c6c6", fam:="automata2t", n:=3, expected:=96, trans:=[[1,1,1],[2,2,1]], outs:=[(1,3,2),(2,3)], isp:=false),
  rec(pid:=533, name:="a2t_0a03c6c6c6", fam:="automata2t", n:=4, expected:=384, trans:=[[1,1,1],[2,2,1]], outs:=[(1,3,2),(2,3)], isp:=false),
  rec(pid:=515, name:="a2t_13cc9a649c", fam:="automata2t", n:=1, expected:=6, trans:=[[2,1,1],[2,1,1]], outs:=[(1,2),(2,3)], isp:=false),
  rec(pid:=515, name:="a2t_13cc9a649c", fam:="automata2t", n:=2, expected:=54, trans:=[[2,1,1],[2,1,1]], outs:=[(1,2),(2,3)], isp:=false),
  rec(pid:=531, name:="a2t_263f3d79ab", fam:="automata2t", n:=1, expected:=3, trans:=[[1,1,1],[1,1,1]], outs:=[(1,2,3),()], isp:=true),
  rec(pid:=503, name:="a2t_3c712d7da0", fam:="automata2t", n:=1, expected:=6, trans:=[[2,1,1],[1,1,1]], outs:=[(1,2,3),(2,3)], isp:=false),
  rec(pid:=503, name:="a2t_3c712d7da0", fam:="automata2t", n:=2, expected:=1296, trans:=[[2,1,1],[1,1,1]], outs:=[(1,2,3),(2,3)], isp:=false),
  rec(pid:=529, name:="a2t_3d40336329", fam:="automata2t", n:=1, expected:=6, trans:=[[2,1,1],[2,2,1]], outs:=[(1,3,2),(1,2)], isp:=false),
  rec(pid:=529, name:="a2t_3d40336329", fam:="automata2t", n:=2, expected:=324, trans:=[[2,1,1],[2,2,1]], outs:=[(1,3,2),(1,2)], isp:=false),
  rec(pid:=520, name:="a2t_42bd0fb0b7", fam:="automata2t", n:=1, expected:=6, trans:=[[1,1,1],[1,1,1]], outs:=[(1,2),(2,3)], isp:=false),
  rec(pid:=520, name:="a2t_42bd0fb0b7", fam:="automata2t", n:=2, expected:=6, trans:=[[1,1,1],[1,1,1]], outs:=[(1,2),(2,3)], isp:=false),
  rec(pid:=520, name:="a2t_42bd0fb0b7", fam:="automata2t", n:=3, expected:=6, trans:=[[1,1,1],[1,1,1]], outs:=[(1,2),(2,3)], isp:=false),
  rec(pid:=520, name:="a2t_42bd0fb0b7", fam:="automata2t", n:=4, expected:=6, trans:=[[1,1,1],[1,1,1]], outs:=[(1,2),(2,3)], isp:=false),
  rec(pid:=509, name:="a2t_4a55975f84", fam:="automata2t", n:=1, expected:=6, trans:=[[2,1,1],[1,1,1]], outs:=[(1,2),(2,3)], isp:=false),
  rec(pid:=509, name:="a2t_4a55975f84", fam:="automata2t", n:=2, expected:=54, trans:=[[2,1,1],[1,1,1]], outs:=[(1,2),(2,3)], isp:=false),
  rec(pid:=513, name:="a2t_5cc3f2be66", fam:="automata2t", n:=1, expected:=2, trans:=[[1,1,1],[1,1,1]], outs:=[(2,3),()], isp:=true),
  rec(pid:=522, name:="a2t_601a16e657", fam:="automata2t", n:=1, expected:=6, trans:=[[2,2,1],[2,1,1]], outs:=[(1,3),(2,3)], isp:=false),
  rec(pid:=522, name:="a2t_601a16e657", fam:="automata2t", n:=2, expected:=54, trans:=[[2,2,1],[2,1,1]], outs:=[(1,3),(2,3)], isp:=false),
  rec(pid:=514, name:="a2t_6265e2c6a7", fam:="automata2t", n:=1, expected:=6, trans:=[[1,2,1],[1,1,1]], outs:=[(1,3),(2,3)], isp:=false),
  rec(pid:=514, name:="a2t_6265e2c6a7", fam:="automata2t", n:=2, expected:=18, trans:=[[1,2,1],[1,1,1]], outs:=[(1,3),(2,3)], isp:=false),
  rec(pid:=514, name:="a2t_6265e2c6a7", fam:="automata2t", n:=3, expected:=54, trans:=[[1,2,1],[1,1,1]], outs:=[(1,3),(2,3)], isp:=false),
  rec(pid:=514, name:="a2t_6265e2c6a7", fam:="automata2t", n:=4, expected:=162, trans:=[[1,2,1],[1,1,1]], outs:=[(1,3),(2,3)], isp:=false),
  rec(pid:=510, name:="a2t_702df05bbe", fam:="automata2t", n:=1, expected:=3, trans:=[[2,1,1],[2,1,1]], outs:=[(1,2,3),()], isp:=true),
  rec(pid:=508, name:="a2t_78170470ab", fam:="automata2t", n:=1, expected:=3, trans:=[[2,1,1],[1,1,1]], outs:=[(),(1,2,3)], isp:=true),
  rec(pid:=521, name:="a2t_79bbe62a34", fam:="automata2t", n:=1, expected:=6, trans:=[[2,2,1],[2,1,1]], outs:=[(1,2,3),(2,3)], isp:=false),
  rec(pid:=521, name:="a2t_79bbe62a34", fam:="automata2t", n:=2, expected:=54, trans:=[[2,2,1],[2,1,1]], outs:=[(1,2,3),(2,3)], isp:=false),
  rec(pid:=521, name:="a2t_79bbe62a34", fam:="automata2t", n:=3, expected:=486, trans:=[[2,2,1],[2,1,1]], outs:=[(1,2,3),(2,3)], isp:=false),
  rec(pid:=521, name:="a2t_79bbe62a34", fam:="automata2t", n:=4, expected:=4374, trans:=[[2,2,1],[2,1,1]], outs:=[(1,2,3),(2,3)], isp:=false),
  rec(pid:=534, name:="a2t_832573ca08", fam:="automata2t", n:=1, expected:=6, trans:=[[2,2,2],[1,1,1]], outs:=[(1,2,3),(2,3)], isp:=false),
  rec(pid:=534, name:="a2t_832573ca08", fam:="automata2t", n:=2, expected:=36, trans:=[[2,2,2],[1,1,1]], outs:=[(1,2,3),(2,3)], isp:=false),
  rec(pid:=534, name:="a2t_832573ca08", fam:="automata2t", n:=3, expected:=36, trans:=[[2,2,2],[1,1,1]], outs:=[(1,2,3),(2,3)], isp:=false),
  rec(pid:=534, name:="a2t_832573ca08", fam:="automata2t", n:=4, expected:=36, trans:=[[2,2,2],[1,1,1]], outs:=[(1,2,3),(2,3)], isp:=false),
  rec(pid:=518, name:="a2t_963ba94b4c", fam:="automata2t", n:=1, expected:=2, trans:=[[2,1,1],[1,1,1]], outs:=[(1,2),()], isp:=true),
  rec(pid:=532, name:="a2t_9dc6a3e85e", fam:="automata2t", n:=1, expected:=6, trans:=[[1,1,1],[1,1,1]], outs:=[(1,2,3),(2,3)], isp:=false),
  rec(pid:=532, name:="a2t_9dc6a3e85e", fam:="automata2t", n:=2, expected:=18, trans:=[[1,1,1],[1,1,1]], outs:=[(1,2,3),(2,3)], isp:=false),
  rec(pid:=532, name:="a2t_9dc6a3e85e", fam:="automata2t", n:=3, expected:=18, trans:=[[1,1,1],[1,1,1]], outs:=[(1,2,3),(2,3)], isp:=false),
  rec(pid:=532, name:="a2t_9dc6a3e85e", fam:="automata2t", n:=4, expected:=18, trans:=[[1,1,1],[1,1,1]], outs:=[(1,2,3),(2,3)], isp:=false),
  rec(pid:=535, name:="a2t_a15d2e5ada", fam:="automata2t", n:=1, expected:=6, trans:=[[1,1,2],[2,2,1]], outs:=[(1,3,2),(2,3)], isp:=false),
  rec(pid:=535, name:="a2t_a15d2e5ada", fam:="automata2t", n:=2, expected:=48, trans:=[[1,1,2],[2,2,1]], outs:=[(1,3,2),(2,3)], isp:=false),
  rec(pid:=535, name:="a2t_a15d2e5ada", fam:="automata2t", n:=3, expected:=192, trans:=[[1,1,2],[2,2,1]], outs:=[(1,3,2),(2,3)], isp:=false),
  rec(pid:=535, name:="a2t_a15d2e5ada", fam:="automata2t", n:=4, expected:=1536, trans:=[[1,1,2],[2,2,1]], outs:=[(1,3,2),(2,3)], isp:=false),
  rec(pid:=530, name:="a2t_c07f1a1f96", fam:="automata2t", n:=1, expected:=2, trans:=[[2,2,1],[2,1,1]], outs:=[(2,3),()], isp:=true),
  rec(pid:=504, name:="a2t_c15a83795b", fam:="automata2t", n:=1, expected:=2, trans:=[[1,1,1],[1,1,1]], outs:=[(),(2,3)], isp:=true),
  rec(pid:=507, name:="a2t_c4e0162e73", fam:="automata2t", n:=1, expected:=6, trans:=[[2,2,1],[1,1,1]], outs:=[(1,2,3),(2,3)], isp:=false),
  rec(pid:=507, name:="a2t_c4e0162e73", fam:="automata2t", n:=2, expected:=648, trans:=[[2,2,1],[1,1,1]], outs:=[(1,2,3),(2,3)], isp:=false),
  rec(pid:=517, name:="a2t_caaaf76272", fam:="automata2t", n:=1, expected:=3, trans:=[[2,1,1],[1,1,1]], outs:=[(1,2,3),()], isp:=true),
  rec(pid:=512, name:="a2t_cf9be944d3", fam:="automata2t", n:=1, expected:=2, trans:=[[2,1,1],[2,1,1]], outs:=[(1,2),()], isp:=true),
  rec(pid:=527, name:="a2t_d9454a4d19", fam:="automata2t", n:=1, expected:=6, trans:=[[1,2,1],[2,1,1]], outs:=[(2,3),(1,2)], isp:=false),
  rec(pid:=527, name:="a2t_d9454a4d19", fam:="automata2t", n:=2, expected:=54, trans:=[[1,2,1],[2,1,1]], outs:=[(2,3),(1,2)], isp:=false),
  rec(pid:=527, name:="a2t_d9454a4d19", fam:="automata2t", n:=3, expected:=486, trans:=[[1,2,1],[2,1,1]], outs:=[(2,3),(1,2)], isp:=false),
  rec(pid:=526, name:="a2t_dc924f78c6", fam:="automata2t", n:=1, expected:=6, trans:=[[1,1,1],[1,1,1]], outs:=[(2,3),(1,2,3)], isp:=false),
  rec(pid:=526, name:="a2t_dc924f78c6", fam:="automata2t", n:=2, expected:=12, trans:=[[1,1,1],[1,1,1]], outs:=[(2,3),(1,2,3)], isp:=false),
  rec(pid:=526, name:="a2t_dc924f78c6", fam:="automata2t", n:=3, expected:=12, trans:=[[1,1,1],[1,1,1]], outs:=[(2,3),(1,2,3)], isp:=false),
  rec(pid:=526, name:="a2t_dc924f78c6", fam:="automata2t", n:=4, expected:=12, trans:=[[1,1,1],[1,1,1]], outs:=[(2,3),(1,2,3)], isp:=false),
  rec(pid:=506, name:="a2t_dcae5e31f6", fam:="automata2t", n:=1, expected:=3, trans:=[[1,1,1],[1,1,1]], outs:=[(),(1,2,3)], isp:=true),
  rec(pid:=536, name:="a2t_e18bc378b8", fam:="automata2t", n:=1, expected:=6, trans:=[[1,2,1],[1,1,1]], outs:=[(1,2,3),(2,3)], isp:=false),
  rec(pid:=536, name:="a2t_e18bc378b8", fam:="automata2t", n:=2, expected:=324, trans:=[[1,2,1],[1,1,1]], outs:=[(1,2,3),(2,3)], isp:=false),
  rec(pid:=524, name:="a2t_f06881dafb", fam:="automata2t", n:=1, expected:=6, trans:=[[2,2,1],[1,1,1]], outs:=[(1,3,2),(2,3)], isp:=false),
  rec(pid:=524, name:="a2t_f06881dafb", fam:="automata2t", n:=2, expected:=162, trans:=[[2,2,1],[1,1,1]], outs:=[(1,3,2),(2,3)], isp:=false),
  rec(pid:=604, name:="a3t_046682ba05", fam:="automata3t", n:=1, expected:=6, trans:=[[3,3,3],[2,2,1],[1,1,1]], outs:=[(1,3,2),(1,3),(1,2,3)], isp:=false),
  rec(pid:=604, name:="a3t_046682ba05", fam:="automata3t", n:=2, expected:=24, trans:=[[3,3,3],[2,2,1],[1,1,1]], outs:=[(1,3,2),(1,3),(1,2,3)], isp:=false),
  rec(pid:=604, name:="a3t_046682ba05", fam:="automata3t", n:=3, expected:=768, trans:=[[3,3,3],[2,2,1],[1,1,1]], outs:=[(1,3,2),(1,3),(1,2,3)], isp:=false),
  rec(pid:=576, name:="a3t_0dd18b985d", fam:="automata3t", n:=1, expected:=3, trans:=[[3,2,1],[1,1,1],[1,1,1]], outs:=[(1,3,2),(1,2,3),()], isp:=true),
  rec(pid:=594, name:="a3t_0fef337b22", fam:="automata3t", n:=1, expected:=6, trans:=[[2,2,1],[1,2,1],[1,1,1]], outs:=[(1,3),(),(2,3)], isp:=false),
  rec(pid:=594, name:="a3t_0fef337b22", fam:="automata3t", n:=2, expected:=24, trans:=[[2,2,1],[1,2,1],[1,1,1]], outs:=[(1,3),(),(2,3)], isp:=false),
  rec(pid:=594, name:="a3t_0fef337b22", fam:="automata3t", n:=3, expected:=192, trans:=[[2,2,1],[1,2,1],[1,1,1]], outs:=[(1,3),(),(2,3)], isp:=false),
  rec(pid:=575, name:="a3t_1b8f9a9b6a", fam:="automata3t", n:=1, expected:=6, trans:=[[3,1,1],[1,1,1],[1,1,1]], outs:=[(1,2),(2,3),()], isp:=false),
  rec(pid:=575, name:="a3t_1b8f9a9b6a", fam:="automata3t", n:=2, expected:=48, trans:=[[3,1,1],[1,1,1],[1,1,1]], outs:=[(1,2),(2,3),()], isp:=false),
  rec(pid:=575, name:="a3t_1b8f9a9b6a", fam:="automata3t", n:=3, expected:=768, trans:=[[3,1,1],[1,1,1],[1,1,1]], outs:=[(1,2),(2,3),()], isp:=false),
  rec(pid:=596, name:="a3t_22a0fb4116", fam:="automata3t", n:=1, expected:=6, trans:=[[2,2,1],[1,1,1],[1,1,1]], outs:=[(),(1,2),(2,3)], isp:=false),
  rec(pid:=596, name:="a3t_22a0fb4116", fam:="automata3t", n:=2, expected:=24, trans:=[[2,2,1],[1,1,1],[1,1,1]], outs:=[(),(1,2),(2,3)], isp:=false),
  rec(pid:=596, name:="a3t_22a0fb4116", fam:="automata3t", n:=3, expected:=48, trans:=[[2,2,1],[1,1,1],[1,1,1]], outs:=[(),(1,2),(2,3)], isp:=false),
  rec(pid:=598, name:="a3t_23245363e4", fam:="automata3t", n:=1, expected:=6, trans:=[[1,1,1],[3,3,1],[1,1,1]], outs:=[(),(1,2,3),(2,3)], isp:=false),
  rec(pid:=598, name:="a3t_23245363e4", fam:="automata3t", n:=2, expected:=24, trans:=[[1,1,1],[3,3,1],[1,1,1]], outs:=[(),(1,2,3),(2,3)], isp:=false),
  rec(pid:=598, name:="a3t_23245363e4", fam:="automata3t", n:=3, expected:=24, trans:=[[1,1,1],[3,3,1],[1,1,1]], outs:=[(),(1,2,3),(2,3)], isp:=false),
  rec(pid:=593, name:="a3t_23cef0f824", fam:="automata3t", n:=1, expected:=6, trans:=[[3,3,1],[1,1,1],[1,1,1]], outs:=[(),(1,2),(2,3)], isp:=false),
  rec(pid:=593, name:="a3t_23cef0f824", fam:="automata3t", n:=2, expected:=24, trans:=[[3,3,1],[1,1,1],[1,1,1]], outs:=[(),(1,2),(2,3)], isp:=false),
  rec(pid:=593, name:="a3t_23cef0f824", fam:="automata3t", n:=3, expected:=192, trans:=[[3,3,1],[1,1,1],[1,1,1]], outs:=[(),(1,2),(2,3)], isp:=false),
  rec(pid:=586, name:="a3t_36185a09fa", fam:="automata3t", n:=1, expected:=6, trans:=[[1,1,1],[1,1,1],[1,1,1]], outs:=[(1,2,3),(2,3),()], isp:=false),
  rec(pid:=586, name:="a3t_36185a09fa", fam:="automata3t", n:=2, expected:=18, trans:=[[1,1,1],[1,1,1],[1,1,1]], outs:=[(1,2,3),(2,3),()], isp:=false),
  rec(pid:=586, name:="a3t_36185a09fa", fam:="automata3t", n:=3, expected:=18, trans:=[[1,1,1],[1,1,1],[1,1,1]], outs:=[(1,2,3),(2,3),()], isp:=false),
  rec(pid:=566, name:="a3t_387f365ee5", fam:="automata3t", n:=1, expected:=6, trans:=[[2,2,1],[1,1,1],[1,1,1]], outs:=[(1,2,3),(2,3),()], isp:=false),
  rec(pid:=566, name:="a3t_387f365ee5", fam:="automata3t", n:=2, expected:=648, trans:=[[2,2,1],[1,1,1],[1,1,1]], outs:=[(1,2,3),(2,3),()], isp:=false),
  rec(pid:=568, name:="a3t_39ed3d0150", fam:="automata3t", n:=1, expected:=2, trans:=[[1,2,1],[1,1,1],[1,1,1]], outs:=[(),(2,3),()], isp:=true),
  rec(pid:=590, name:="a3t_4065336a61", fam:="automata3t", n:=1, expected:=6, trans:=[[1,1,1],[2,1,1],[1,1,1]], outs:=[(1,2),(),(2,3)], isp:=false),
  rec(pid:=590, name:="a3t_4065336a61", fam:="automata3t", n:=2, expected:=24, trans:=[[1,1,1],[2,1,1],[1,1,1]], outs:=[(1,2),(),(2,3)], isp:=false),
  rec(pid:=590, name:="a3t_4065336a61", fam:="automata3t", n:=3, expected:=384, trans:=[[1,1,1],[2,1,1],[1,1,1]], outs:=[(1,2),(),(2,3)], isp:=false),
  rec(pid:=571, name:="a3t_48a472f3c0", fam:="automata3t", n:=1, expected:=2, trans:=[[1,1,1],[1,1,1],[1,1,1]], outs:=[(),(2,3),()], isp:=true),
  rec(pid:=603, name:="a3t_4b5207dd76", fam:="automata3t", n:=1, expected:=6, trans:=[[1,1,1],[3,2,3],[2,1,1]], outs:=[(),(1,3),(1,2)], isp:=false),
  rec(pid:=603, name:="a3t_4b5207dd76", fam:="automata3t", n:=2, expected:=24, trans:=[[1,1,1],[3,2,3],[2,1,1]], outs:=[(),(1,3),(1,2)], isp:=false),
  rec(pid:=603, name:="a3t_4b5207dd76", fam:="automata3t", n:=3, expected:=1536, trans:=[[1,1,1],[3,2,3],[2,1,1]], outs:=[(),(1,3),(1,2)], isp:=false),
  rec(pid:=582, name:="a3t_4e5f6d7ac9", fam:="automata3t", n:=1, expected:=6, trans:=[[1,1,1],[1,1,1],[1,1,1]], outs:=[(1,2),(2,3),(2,3)], isp:=false),
  rec(pid:=582, name:="a3t_4e5f6d7ac9", fam:="automata3t", n:=2, expected:=6, trans:=[[1,1,1],[1,1,1],[1,1,1]], outs:=[(1,2),(2,3),(2,3)], isp:=false),
  rec(pid:=582, name:="a3t_4e5f6d7ac9", fam:="automata3t", n:=3, expected:=6, trans:=[[1,1,1],[1,1,1],[1,1,1]], outs:=[(1,2),(2,3),(2,3)], isp:=false),
  rec(pid:=567, name:="a3t_61c7e95545", fam:="automata3t", n:=1, expected:=6, trans:=[[3,1,1],[2,2,2],[1,1,1]], outs:=[(1,2,3),(2,3),()], isp:=false),
  rec(pid:=567, name:="a3t_61c7e95545", fam:="automata3t", n:=2, expected:=54, trans:=[[3,1,1],[2,2,2],[1,1,1]], outs:=[(1,2,3),(2,3),()], isp:=false),
  rec(pid:=584, name:="a3t_682e300674", fam:="automata3t", n:=1, expected:=6, trans:=[[1,1,1],[1,1,1],[1,1,1]], outs:=[(1,2),(2,3),()], isp:=false),
  rec(pid:=584, name:="a3t_682e300674", fam:="automata3t", n:=2, expected:=12, trans:=[[1,1,1],[1,1,1],[1,1,1]], outs:=[(1,2),(2,3),()], isp:=false),
  rec(pid:=584, name:="a3t_682e300674", fam:="automata3t", n:=3, expected:=12, trans:=[[1,1,1],[1,1,1],[1,1,1]], outs:=[(1,2),(2,3),()], isp:=false),
  rec(pid:=589, name:="a3t_69c4df08dd", fam:="automata3t", n:=1, expected:=2, trans:=[[2,2,1],[2,1,1],[1,1,1]], outs:=[(),(1,2),()], isp:=true),
  rec(pid:=570, name:="a3t_6e410d9db1", fam:="automata3t", n:=1, expected:=2, trans:=[[1,3,1],[1,1,1],[1,1,1]], outs:=[(2,3),(2,3),()], isp:=true),
  rec(pid:=574, name:="a3t_735dd354ca", fam:="automata3t", n:=1, expected:=6, trans:=[[3,1,1],[1,1,1],[1,1,1]], outs:=[(1,2,3),(2,3),()], isp:=false),
  rec(pid:=574, name:="a3t_735dd354ca", fam:="automata3t", n:=2, expected:=162, trans:=[[3,1,1],[1,1,1],[1,1,1]], outs:=[(1,2,3),(2,3),()], isp:=false),
  rec(pid:=574, name:="a3t_735dd354ca", fam:="automata3t", n:=3, expected:=4374, trans:=[[3,1,1],[1,1,1],[1,1,1]], outs:=[(1,2,3),(2,3),()], isp:=false),
  rec(pid:=564, name:="a3t_74161f1d8a", fam:="automata3t", n:=1, expected:=6, trans:=[[1,1,1],[2,1,1],[1,1,1]], outs:=[(1,2,3),(2,3),()], isp:=false),
  rec(pid:=564, name:="a3t_74161f1d8a", fam:="automata3t", n:=2, expected:=648, trans:=[[1,1,1],[2,1,1],[1,1,1]], outs:=[(1,2,3),(2,3),()], isp:=false),
  rec(pid:=587, name:="a3t_7bee9d4261", fam:="automata3t", n:=1, expected:=6, trans:=[[2,2,2],[1,1,1],[1,1,1]], outs:=[(1,2),(2,3),()], isp:=false),
  rec(pid:=587, name:="a3t_7bee9d4261", fam:="automata3t", n:=2, expected:=36, trans:=[[2,2,2],[1,1,1],[1,1,1]], outs:=[(1,2),(2,3),()], isp:=false),
  rec(pid:=587, name:="a3t_7bee9d4261", fam:="automata3t", n:=3, expected:=36, trans:=[[2,2,2],[1,1,1],[1,1,1]], outs:=[(1,2),(2,3),()], isp:=false),
  rec(pid:=600, name:="a3t_7ce047316e", fam:="automata3t", n:=1, expected:=6, trans:=[[1,1,1],[2,2,2],[1,1,1]], outs:=[(1,2,3),(2,3),()], isp:=false),
  rec(pid:=600, name:="a3t_7ce047316e", fam:="automata3t", n:=2, expected:=18, trans:=[[1,1,1],[2,2,2],[1,1,1]], outs:=[(1,2,3),(2,3),()], isp:=false),
  rec(pid:=600, name:="a3t_7ce047316e", fam:="automata3t", n:=3, expected:=18, trans:=[[1,1,1],[2,2,2],[1,1,1]], outs:=[(1,2,3),(2,3),()], isp:=false),
  rec(pid:=579, name:="a3t_7f5049ac71", fam:="automata3t", n:=1, expected:=6, trans:=[[1,3,1],[2,2,2],[1,1,1]], outs:=[(1,2,3),(2,3),()], isp:=false),
  rec(pid:=579, name:="a3t_7f5049ac71", fam:="automata3t", n:=2, expected:=18, trans:=[[1,3,1],[2,2,2],[1,1,1]], outs:=[(1,2,3),(2,3),()], isp:=false),
  rec(pid:=579, name:="a3t_7f5049ac71", fam:="automata3t", n:=3, expected:=54, trans:=[[1,3,1],[2,2,2],[1,1,1]], outs:=[(1,2,3),(2,3),()], isp:=false),
  rec(pid:=572, name:="a3t_874bab8610", fam:="automata3t", n:=1, expected:=2, trans:=[[2,1,1],[1,1,1],[1,1,1]], outs:=[(1,2),(),()], isp:=true),
  rec(pid:=599, name:="a3t_87516832c3", fam:="automata3t", n:=1, expected:=6, trans:=[[1,3,1],[1,1,1],[1,1,1]], outs:=[(1,3),(2,3),()], isp:=false),
  rec(pid:=599, name:="a3t_87516832c3", fam:="automata3t", n:=2, expected:=12, trans:=[[1,3,1],[1,1,1],[1,1,1]], outs:=[(1,3),(2,3),()], isp:=false),
  rec(pid:=599, name:="a3t_87516832c3", fam:="automata3t", n:=3, expected:=24, trans:=[[1,3,1],[1,1,1],[1,1,1]], outs:=[(1,3),(2,3),()], isp:=false),
  rec(pid:=601, name:="a3t_8ae46d1b57", fam:="automata3t", n:=1, expected:=6, trans:=[[3,3,1],[1,1,1],[1,1,1]], outs:=[(),(1,2,3),(2,3)], isp:=false),
  rec(pid:=601, name:="a3t_8ae46d1b57", fam:="automata3t", n:=2, expected:=24, trans:=[[3,3,1],[1,1,1],[1,1,1]], outs:=[(),(1,2,3),(2,3)], isp:=false),
  rec(pid:=601, name:="a3t_8ae46d1b57", fam:="automata3t", n:=3, expected:=384, trans:=[[3,3,1],[1,1,1],[1,1,1]], outs:=[(),(1,2,3),(2,3)], isp:=false),
  rec(pid:=580, name:="a3t_8fd0445681", fam:="automata3t", n:=1, expected:=6, trans:=[[2,3,2],[1,1,1],[1,1,1]], outs:=[(1,3),(2,3),()], isp:=false),
  rec(pid:=580, name:="a3t_8fd0445681", fam:="automata3t", n:=2, expected:=108, trans:=[[2,3,2],[1,1,1],[1,1,1]], outs:=[(1,3),(2,3),()], isp:=false),
  rec(pid:=569, name:="a3t_9c31b7224f", fam:="automata3t", n:=1, expected:=6, trans:=[[2,1,1],[1,1,1],[1,1,1]], outs:=[(1,2),(2,3),()], isp:=false),
  rec(pid:=569, name:="a3t_9c31b7224f", fam:="automata3t", n:=2, expected:=324, trans:=[[2,1,1],[1,1,1],[1,1,1]], outs:=[(1,2),(2,3),()], isp:=false),
  rec(pid:=565, name:="a3t_9cab89e682", fam:="automata3t", n:=1, expected:=6, trans:=[[2,2,1],[2,1,1],[1,1,1]], outs:=[(1,2,3),(2,3),()], isp:=false),
  rec(pid:=565, name:="a3t_9cab89e682", fam:="automata3t", n:=2, expected:=162, trans:=[[2,2,1],[2,1,1],[1,1,1]], outs:=[(1,2,3),(2,3),()], isp:=false),
  rec(pid:=585, name:="a3t_a07bbb6731", fam:="automata3t", n:=1, expected:=2, trans:=[[2,3,1],[1,1,1],[1,1,1]], outs:=[(),(2,3),()], isp:=true),
  rec(pid:=581, name:="a3t_aaf209b8b6", fam:="automata3t", n:=1, expected:=2, trans:=[[1,1,1],[1,1,1],[1,1,1]], outs:=[(2,3),(),()], isp:=true),
  rec(pid:=573, name:="a3t_b60ceee564", fam:="automata3t", n:=1, expected:=3, trans:=[[1,1,1],[1,1,1],[1,1,1]], outs:=[(),(1,2,3),()], isp:=true),
  rec(pid:=562, name:="a3t_b7bfdb3d78", fam:="automata3t", n:=1, expected:=6, trans:=[[2,1,1],[1,1,1],[1,1,1]], outs:=[(1,2,3),(2,3),()], isp:=false),
  rec(pid:=562, name:="a3t_b7bfdb3d78", fam:="automata3t", n:=2, expected:=1296, trans:=[[2,1,1],[1,1,1],[1,1,1]], outs:=[(1,2,3),(2,3),()], isp:=false),
  rec(pid:=592, name:="a3t_cc348c382f", fam:="automata3t", n:=1, expected:=6, trans:=[[3,3,3],[2,1,1],[1,1,1]], outs:=[(1,2),(1,2),(2,3)], isp:=false),
  rec(pid:=592, name:="a3t_cc348c382f", fam:="automata3t", n:=2, expected:=18, trans:=[[3,3,3],[2,1,1],[1,1,1]], outs:=[(1,2),(1,2),(2,3)], isp:=false),
  rec(pid:=592, name:="a3t_cc348c382f", fam:="automata3t", n:=3, expected:=162, trans:=[[3,3,3],[2,1,1],[1,1,1]], outs:=[(1,2),(1,2),(2,3)], isp:=false),
  rec(pid:=588, name:="a3t_d50e0cd179", fam:="automata3t", n:=1, expected:=6, trans:=[[1,1,1],[2,2,1],[1,1,1]], outs:=[(),(2,3),(1,2,3)], isp:=false),
  rec(pid:=588, name:="a3t_d50e0cd179", fam:="automata3t", n:=2, expected:=24, trans:=[[1,1,1],[2,2,1],[1,1,1]], outs:=[(),(2,3),(1,2,3)], isp:=false),
  rec(pid:=588, name:="a3t_d50e0cd179", fam:="automata3t", n:=3, expected:=96, trans:=[[1,1,1],[2,2,1],[1,1,1]], outs:=[(),(2,3),(1,2,3)], isp:=false),
  rec(pid:=602, name:="a3t_d6898a49ac", fam:="automata3t", n:=1, expected:=6, trans:=[[2,2,2],[3,1,1],[1,1,1]], outs:=[(2,3),(1,2),(2,3)], isp:=false),
  rec(pid:=602, name:="a3t_d6898a49ac", fam:="automata3t", n:=2, expected:=18, trans:=[[2,2,2],[3,1,1],[1,1,1]], outs:=[(2,3),(1,2),(2,3)], isp:=false),
  rec(pid:=602, name:="a3t_d6898a49ac", fam:="automata3t", n:=3, expected:=162, trans:=[[2,2,2],[3,1,1],[1,1,1]], outs:=[(2,3),(1,2),(2,3)], isp:=false),
  rec(pid:=583, name:="a3t_e1caea0d97", fam:="automata3t", n:=1, expected:=2, trans:=[[2,1,1],[1,1,1],[1,1,1]], outs:=[(),(2,3),()], isp:=true),
  rec(pid:=597, name:="a3t_e37ee12988", fam:="automata3t", n:=1, expected:=2, trans:=[[1,2,1],[2,3,2],[2,1,1]], outs:=[(2,3),(),()], isp:=true),
  rec(pid:=563, name:="a3t_ec647add67", fam:="automata3t", n:=1, expected:=3, trans:=[[2,1,1],[1,1,1],[1,1,1]], outs:=[(),(1,2,3),()], isp:=true),
  rec(pid:=595, name:="a3t_f8b0e37818", fam:="automata3t", n:=1, expected:=6, trans:=[[3,3,2],[1,2,1],[1,1,1]], outs:=[(1,2),(1,3),(2,3)], isp:=false),
  rec(pid:=595, name:="a3t_f8b0e37818", fam:="automata3t", n:=2, expected:=18, trans:=[[3,3,2],[1,2,1],[1,1,1]], outs:=[(1,2),(1,3),(2,3)], isp:=false),
  rec(pid:=595, name:="a3t_f8b0e37818", fam:="automata3t", n:=3, expected:=486, trans:=[[3,3,2],[1,2,1],[1,1,1]], outs:=[(1,2),(1,3),(2,3)], isp:=false),
  rec(pid:=7, name:="hanoi3", fam:="hanoi", n:=1, expected:=6, trans:=[], outs:=[], isp:=false),
  rec(pid:=7, name:="hanoi3", fam:="hanoi", n:=2, expected:=648, trans:=[], outs:=[], isp:=false),
];;

nmchain := function(G, prefer_normal)
  local cur, ms, nms, pick, facs, allnorm, idx;
  cur := G; facs := []; allnorm := true;
  while Size(cur) > 1 do
    ms := MaximalSubgroups(cur);
    if prefer_normal then
      nms := Filtered(ms, m -> IsNormal(cur, m));
    else
      nms := Filtered(ms, m -> not IsNormal(cur, m));
    fi;
    if Length(nms) > 0 then pick := nms[1]; else pick := ms[1]; fi;
    idx := Index(cur, pick);
    Add(facs, idx);
    if not IsNormal(cur, pick) then allnorm := false; fi;
    cur := pick;
  od;
  return [facs, allnorm];
end;;
J := function(l) return JoinStringsWithSeparator(List(l, String), ","); end;;
for t in tasks do
  if t.fam = "hanoi" then
    G := SelfSimilarLevelQuotient(HanoiGroup(3), t.n);
  else
    gens := [];
    for s in [1..Length(t.trans)] do
      Add(gens, ActivityPerm(MealyElement(t.trans, t.outs, s), t.n));
    od;
    G := Group(gens);
  fi;
  ord := Size(G);
  ms := MaximalSubgroups(G);
  idx := List(ms, m -> Index(G, m));
  normidx := List(Filtered(ms, m -> IsNormal(G, m)), m -> Index(G, m));
  nonnorm := ForAny(ms, m -> not IsNormal(G, m));
  nres := nmchain(G, true);
  ares := nmchain(G, false);
  line := JoinStringsWithSeparator([
    "TASK", String(t.pid), t.name, t.fam, String(t.n), String(ord),
    String(Length(ms)), J(Set(idx)), J(Collected(idx)), J(Set(normidx)),
    String(nonnorm), J(nres[1]), String(nres[2]), J(ares[1]), String(ares[2])
  ], "\t");
  WriteAll(outstream, Concatenation(line, "\n"));
od;
CloseStream(outstream);
QUIT;
