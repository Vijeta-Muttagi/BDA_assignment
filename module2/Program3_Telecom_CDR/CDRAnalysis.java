import java.io.IOException;

import org.apache.hadoop.conf.Configuration;
import org.apache.hadoop.fs.Path;
import org.apache.hadoop.io.IntWritable;
import org.apache.hadoop.io.Text;
import org.apache.hadoop.mapreduce.Job;
import org.apache.hadoop.mapreduce.Mapper;
import org.apache.hadoop.mapreduce.Reducer;
import org.apache.hadoop.mapreduce.lib.input.FileInputFormat;
import org.apache.hadoop.mapreduce.lib.output.FileOutputFormat;

public class CDRAnalysis {

    public static class CDRMapper
            extends Mapper<Object, Text, Text, IntWritable> {

        private final Text tower = new Text();
        private final IntWritable one = new IntWritable(1);

        public void map(Object key, Text value, Context context)
                throws IOException, InterruptedException {

            String[] fields = value.toString().trim().split(",");

            if (fields.length == 3
                    && fields[2].trim().equalsIgnoreCase("DROPPED")) {
                tower.set(fields[0].trim());
                context.write(tower, one);
            }
        }
    }

    public static class CDRReducer
            extends Reducer<Text, IntWritable, Text, IntWritable> {

        private final IntWritable result = new IntWritable();

        public void reduce(Text key, Iterable<IntWritable> values,
                           Context context)
                throws IOException, InterruptedException {

            int total = 0;

            for (IntWritable value : values) {
                total += value.get();
            }

            result.set(total);
            context.write(key, result);
        }
    }

    public static void main(String[] args) throws Exception {

        if (args.length != 2) {
            System.err.println(
                    "Usage: CDRAnalysis <input path> <output path>");
            System.exit(2);
        }

        Job job = Job.getInstance(
                new Configuration(), "Telecom CDR Dropped Call Analysis");

        job.setJarByClass(CDRAnalysis.class);
        job.setMapperClass(CDRMapper.class);
        job.setCombinerClass(CDRReducer.class);
        job.setReducerClass(CDRReducer.class);

        job.setOutputKeyClass(Text.class);
        job.setOutputValueClass(IntWritable.class);

        FileInputFormat.addInputPath(job, new Path(args[0]));
        FileOutputFormat.setOutputPath(job, new Path(args[1]));

        System.exit(job.waitForCompletion(true) ? 0 : 1);
    }
}
