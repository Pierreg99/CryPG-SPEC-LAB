import edu.mit.csail.sdg.alloy4.A4Reporter;
import edu.mit.csail.sdg.parser.CompUtil;
import edu.mit.csail.sdg.translator.A4Options;
import edu.mit.csail.sdg.translator.TranslateAlloyToKodkod;
public class AlloyCheck {
 public static void main(String[] args) throws Exception {
  var reporter=A4Reporter.NOP;
  var world=CompUtil.parseEverything_fromFile(reporter,null,args[0]);
  var commands=world.getAllCommands();
  if(commands.size()!=3)throw new IllegalStateException("Expected 3 commands");
  boolean[] expected={false,true,true};
  for(int i=0;i<commands.size();i++){
   var cmd=commands.get(i);
   var solution=TranslateAlloyToKodkod.execute_command(reporter,world.getAllReachableSigs(),cmd,new A4Options());
   boolean actual=solution.satisfiable();
   System.out.println("ALLOY "+cmd.label+" satisfiable="+actual);
   if(actual!=expected[i])throw new IllegalStateException("Unexpected bounded result");
  }
 }
}
