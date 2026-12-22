SELECT v.poll_id, v.voter_id, a.display_name, v.choice
FROM current_votes AS v
JOIN accounts AS a ON a.id = v.voter_id
WHERE v.poll_id = 41
ORDER BY v.voter_id;
