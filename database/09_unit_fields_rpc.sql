-- 유닛 학습을 위해 공개 카드 RPC에 level/unit/unitOrder/baseWord 필드 추가
create or replace function public.onecut_public_cards()
returns jsonb language sql security definer set search_path = public,pg_temp as $$
  select coalesce(jsonb_agg(jsonb_build_object(
    'id',c->>'id','word',c->>'word','pos',c->>'pos','ipa',c->>'ipa',
    'hangul',c->>'hangul','meaning',c->>'meaning',
    'stress',c->'stress','mnemonic',c->>'mnemonic','scene',c->>'scene',
    'sceneSpeech',c->>'sceneSpeech',
    'sceneImage',c->>'sceneImage','sceneImageMode','clean',
    'example',c->>'example','translation',c->>'translation','status','published',
    'level',coalesce((c->>'level')::integer,1),
    'unit',coalesce((c->>'unit')::integer,1),
    'unitOrder',coalesce((c->>'unitOrder')::integer,0),
    'baseWord',coalesce(c->>'baseWord',c->>'word')
   )), '[]'::jsonb)
  from public.onecut_state st, lateral jsonb_array_elements(st.cards) c
  where st.id=1 and c->>'status'='published'
    and c->>'sceneImageMode'='clean' and c->>'imageChecked'='true'
    and c->>'sourceChecked'='true'
    and coalesce(jsonb_array_length(c->'flags'),0)=0
$$;

revoke all on function public.onecut_public_cards() from public,anon,authenticated;
grant execute on function public.onecut_public_cards() to service_role;
