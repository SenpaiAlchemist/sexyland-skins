var Files=Java.type('java.nio.file.Files'),Paths=Java.type('java.nio.file.Paths');
var NbtIo=Java.type('net.minecraft.nbt.NbtIo'),CT=Java.type('net.minecraft.nbt.CompoundTag');
var DI=Java.type('java.io.DataInput');var rd=null;
var ms=NbtIo.class.getMethods();for(var i=0;i<ms.length;i++){var p=ms[i].getParameterTypes();if(p.length==1&&p[0]==DI.class&&ms[i].getReturnType()==CT.class)rd=ms[i];}
if(rd==null)return 'no read';
var dims=[['minecraft:overworld','world/region'],['minecraft:the_nether','world/DIM-1/region'],['minecraft:the_end','world/DIM1/region'],['aether:the_aether','world/dimensions/aether/the_aether/region'],['minecells:prison','world/dimensions/minecells/prison/region'],['minecells:promenade','world/dimensions/minecells/promenade/region'],['otherworld:elemental_nexus','world/dimensions/otherworld/elemental_nexus/region']];
var MAX=__MAX__;
var job=function(){
 var out=new java.io.PrintWriter(Files.newBufferedWriter(Paths.get('sl_scan.txt')));
 var prog=function(s){try{Files.write(Paths.get('sl_scan_prog.txt'),(''+s).getBytes('UTF-8'));}catch(x){}};
 var t0=java.lang.System.currentTimeMillis(),nf=0,nc=0,err=0;
 for(var d=0;d<dims.length;d++){var dir=Paths.get(dims[d][1]);if(!Files.isDirectory(dir))continue;
  var st=Files.newDirectoryStream(dir,'*.mca');var it=st.iterator();
  while(it.hasNext()){var f=it.next();if(MAX>0&&nf>=MAX)break;nf++;
   var raf=null;try{raf=new java.io.RandomAccessFile(f.toFile(),'r');if(raf.length()<8192){raf.close();continue;}
    var hdr;hdr=java.lang.reflect.Array.newInstance(java.lang.Byte.TYPE,4096);raf.readFully(hdr);
    for(var c=0;c<1024;c++){var o=((hdr[c*4]&255)<<16)|((hdr[c*4+1]&255)<<8)|(hdr[c*4+2]&255);if(o==0)continue;
     try{raf.seek(o*4096);var len=raf.readInt();var typ=raf.readByte();if(len<=1||len>8000000)continue;var buf=java.lang.reflect.Array.newInstance(java.lang.Byte.TYPE,len-1);raf.readFully(buf);
      var is=new java.io.ByteArrayInputStream(buf);var ins=typ==2?new java.util.zip.InflaterInputStream(is):(typ==1?new java.util.zip.GZIPInputStream(is):is);
      var tag=rd.invoke(null,new java.io.DataInputStream(new java.io.BufferedInputStream(ins)));nc++;
      var inh=tag.m_128454_('InhabitedTime'),cx=tag.m_128451_('xPos'),cz=tag.m_128451_('zPos');
      if(inh>0)out.println('I|'+dims[d][0]+'|'+cx+'|'+cz+'|'+inh);
      if(tag.m_128441_('structures')){var s=tag.m_128469_('structures').m_128469_('starts');var ks=s.m_128431_().iterator();
       while(ks.hasNext()){var k=ks.next();var sc=s.m_128469_(k);if((''+sc.m_128461_('id'))=='INVALID')continue;var ch=sc.m_128437_('Children',10);
        var b=[1e9,1e9,1e9,-1e9,-1e9,-1e9];for(var j=0;j<ch.size();j++){var bb=ch.m_128728_(j).m_128465_('BB');if(bb.length<6)continue;for(var q=0;q<3;q++){if(bb[q]<b[q])b[q]=bb[q];if(bb[q+3]>b[q+3])b[q+3]=bb[q+3];}}
        out.println('S|'+dims[d][0]+'|'+k+'|'+cx+'|'+cz+'|'+b.join(',')+'|'+ch.size());}}
     }catch(x){err++;}}
   }catch(x){err++;}finally{if(raf)raf.close();}
   if(nf%10==0){out.flush();prog(nf+' files '+nc+' chunks err='+err+' '+((java.lang.System.currentTimeMillis()-t0)/1000)+'s '+dims[d][0]);}
  }st.close();if(MAX>0&&nf>=MAX)break;}
 out.close();prog('DONE '+nf+' files '+nc+' chunks err='+err+' '+((java.lang.System.currentTimeMillis()-t0)/1000)+'s');
};
var th=new java.lang.Thread(new java.lang.Runnable({run:job}));th.setPriority(1);th.setDaemon(true);th.setName('sl-scan');th.start();
return 'lanzado '+rd.getName();
