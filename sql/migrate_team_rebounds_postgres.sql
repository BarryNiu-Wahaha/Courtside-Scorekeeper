ALTER TABLE events DROP CONSTRAINT chk_attribution, ADD CONSTRAINT chk_attribution CHECK (
        (team_side = 'HOME' AND player_id IS NOT NULL AND player_name IS NOT NULL AND jersey_number IS NOT NULL AND jersey_number BETWEEN 0 AND 99)
        OR ((team_side = 'AWAY' OR (team_side = 'HOME' AND event_type IN ('OFF_REBOUND','DEF_REBOUND'))) AND player_id IS NULL AND player_name IS NULL AND jersey_number IS NULL)
    );
