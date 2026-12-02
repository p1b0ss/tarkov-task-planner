from dataclasses import replace
from recognition import PageAnalyzer, ScreenAnalysis, ScreenKind
from web_server import _match_screenshot_task_candidates
import cv2
from pathlib import Path


def test_real_task_overview():
    image = cv2.imread(str(Path(__file__).parents[1] / 'sample-tasks.png'))
    result = PageAnalyzer().analyze(image)
    assert result.kind == ScreenKind.TASK_OVERVIEW
    assert result.trader is None
    assert set(result.text_lines) == {'人间地狱-2', '质量标准', '软禁', '风波', '秘制食谱',
                                     '财不外露', '麻醉', '影子雇员', '化学橱柜', '恶意环伺'}


def test_overview_matches_multiple_traders_and_rejects_ambiguous_names():
    analysis = ScreenAnalysis(ScreenKind.TASK_OVERVIEW, None, ['麻醉', '软禁'], True,
        diagnostics={'task_list_ocr': [
            {'text': title, 'confidence': .99, 'bounds': [300, y, 500, y+25]}
            for title, y in [('麻醉', 100), ('软禁', 200)]]})
    catalog = [dict(snapshot_id=1, source_task_id='a', title='麻醉', trader='Prapor'),
               dict(snapshot_id=1, source_task_id='b', title='软禁', trader='Skier')]
    matches = _match_screenshot_task_candidates(analysis, catalog, [], 'test', 1)
    assert [item['trader'] for item in matches] == ['Prapor', 'Skier']
    catalog.append(dict(snapshot_id=1, source_task_id='c', title='软禁', trader='Therapist'))
    matches = _match_screenshot_task_candidates(analysis, catalog, [], 'test', 1)
    assert [item['title'] for item in matches] == ['麻醉']


def test_exact_title_wins_over_numbered_sequel():
    analysis = ScreenAnalysis(ScreenKind.TASK_OVERVIEW, None, ['软禁'], True,
        diagnostics={'task_list_ocr': [{'text': '软禁', 'confidence': .99, 'bounds': [300, 100, 500, 125]}]})
    catalog = [dict(snapshot_id=1, source_task_id='a', title='软禁', trader='Skier'),
               dict(snapshot_id=1, source_task_id='b', title='软禁 - 2', trader='Skier')]
    assert _match_screenshot_task_candidates(analysis, catalog, [], 'test', 1)[0]['source_task_id'] == 'a'
