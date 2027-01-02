from datetime import datetime, timezone
from .lineups import calculate_plus_minus

STAT_KEYS = ('points','fgm','fga','threeMade','threeAttempts','ftm','fta','offensive','defensive','rebounds','assists','steals','blocks','turnovers','fouls')

def add_event(s, e):
    t=e.event_type; s['points']+=e.points_value
    if t in ('2PT_MADE','3PT_MADE'): s['fgm']+=1
    if t.startswith(('2PT_','3PT_')): s['fga']+=1
    if t=='3PT_MADE': s['threeMade']+=1
    if t.startswith('3PT_'): s['threeAttempts']+=1
    if t=='FT_MADE': s['ftm']+=1
    if t.startswith('FT_'): s['fta']+=1
    mapping={'OFF_REBOUND':'offensive','DEF_REBOUND':'defensive','ASSIST':'assists','STEAL':'steals','BLOCK':'blocks','TURNOVER':'turnovers','FOUL':'fouls'}
    if t in mapping:s[mapping[t]]+=1
    s['rebounds']=s['offensive']+s['defensive']

def build_snapshot(revision, roster, games):
    output=[]
    for game in games:
        if game.get('deleted'): continue
        totals={}
        for p in game['participation']:
            totals[p['player_id']]={'player_id':p['player_id'],'player_name':'Guest Player' if p['player_id']=='P_GUEST' else p['player_name'],'jersey_number':p['jersey_number'],'played_ms':p['played_ms'],'played_count':p['played_count'],'starter_count':p['starter_count'],'designated_count':p['designated_count'],'stats':dict.fromkeys(STAT_KEYS, 0)}
        home_stats=dict.fromkeys(STAT_KEYS,0); away_stats=dict.fromkeys(STAT_KEYS,0)
        boards=dict.fromkeys(STAT_KEYS,0)
        for e in game['events']:
            if e.is_voided: continue
            add_event(home_stats if e.team_side=='HOME' else away_stats,e)
            if e.team_side=='HOME' and not e.player_id: add_event(boards,e)
            if e.team_side=='HOME' and e.player_id in totals: add_event(totals[e.player_id]['stats'],e)
        lineups=game.get('lineups') or game.get('upload',{}).get('lineups') or {}
        pm=calculate_plus_minus(game['events'],lineups.get('snapshots',[]),game['participation'])
        for pid,row in totals.items():row.update(plus_minus=pm[pid]['value'],plus_minus_status=pm[pid]['status'])
        details=game.get('upload',{}).get('game_details') or game.get('game_details') or {}
        output.append({'game_id':game['game_id'],'game_date':game['game_date'].isoformat(),'opponent':game['opponent'],'home_points':home_stats['points'],'away_points':away_stats['points'],'coverage':game['coverage'],'players':list(totals.values()),'home_stats':home_stats,'away_stats':away_stats,'category':details.get('category'),'duration_ms':details.get('duration_ms'),'stats_complete':details.get('stats_complete') is True})
        if boards['rebounds']: output[-1]['team_rebounds']={k:boards[k] for k in ('offensive','defensive','rebounds')}
    public_roster=[{k:p.get(k) for k in ('player_id','player_name','jersey_number','enrollment_year','status_override')} for p in roster if p['player_id']!='P_GUEST']
    return {'schema_version':1,'revision':revision,'generated_at':datetime.now(timezone.utc).isoformat().replace('+00:00','Z'),'roster':public_roster,'games':output}
