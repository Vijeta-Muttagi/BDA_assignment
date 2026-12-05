clicks = LOAD 'clickstream.csv' USING PigStorage(',')
    AS (user_id:chararray, event:chararray, duration:int);

cleaned = FILTER clicks BY duration > 0;

grouped = GROUP cleaned BY event;

summary = FOREACH grouped GENERATE
    group AS event,
    COUNT(cleaned) AS total_events,
    SUM(cleaned.duration) AS total_duration;

DUMP summary;
