SELECT choice,
       COUNT(*) AS votes
FROM current_votes
WHERE poll_id = 41
GROUP BY choice
ORDER BY choice;
