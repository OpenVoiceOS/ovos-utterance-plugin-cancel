"""A verb such as "cancel" with no object is a request or an answer, it does not drop the utterance."""
import pytest

from ovos_utterance_plugin_cancel import NevermindPlugin

# a request for another skill, in the word order of the language, and the verb alone
REQUESTS = [
    ("en-US", "cancel my alarm"),
    ("en-US", "i want to cancel"),
    ("en-US", "cancel"),
    ("da-DK", "annuller min alarm"),
    ("da-DK", "jeg vil annullere"),
    ("de-DE", "ich möchte meinen Wecker abbrechen"),
    ("de-DE", "abbrechen"),
    ("es-ES", "cancela mi alarma"),
    ("es-ES", "quiero cancelar"),
    ("fr-FR", "annule mon réveil"),
    ("fr-FR", "je veux annuler"),
    ("ca-ES", "cancel·la la meva alarma"),
    ("ca-ES", "vull cancel·lar"),
    ("gl-ES", "cancela a miña alarma"),
    ("gl-ES", "quero cancelar"),
    ("it-IT", "annulla la mia sveglia"),
    ("it-IT", "annulla"),
    ("it-IT", "dimentica"),
    ("nl-NL", "ik wil mijn wekker annuleren"),
    ("nl-NL", "kun je de timer annuleren"),
    ("nl-NL", "annuleren"),
    ("pt-PT", "cancela o meu alarme"),
    ("pt-PT", "quero cancelar"),
    ("pt-PT", "cancelar"),
    ("pt-PT", "diz-me quando alguém se esquece"),
    ("pt-BR", "cancele o meu alarme"),
    ("pt-BR", "quero que você cancele"),
    ("pt-BR", "cancele"),
    ("pt-BR", "não quero que ele esqueça"),
]

CANCELS = [
    ("it-IT", "imposta un timer no annullalo"),
    ("it-IT", "imposta un timer lascia perdere"),
    ("it-IT", "imposta un timer annulla quello"),
    ("nl-NL", "zet een timer laat maar zitten"),
    ("nl-NL", "zet een timer vergeet het"),
    ("pt-PT", "liga a luz da não esquece isso"),
    ("pt-PT", "liga a luz da cancela isso"),
    ("pt-BR", "acenda a luz da esqueça isso"),
    ("pt-BR", "acenda a luz da deixa pra lá"),
]


@pytest.fixture(scope="module")
def plugin():
    return NevermindPlugin()


@pytest.mark.parametrize("lang, utterance", REQUESTS)
def test_a_request_reaches_the_skills(plugin, lang, utterance):
    assert plugin.transform([utterance], {"lang": lang}) == ([utterance], {})


@pytest.mark.parametrize("lang, utterance", CANCELS)
def test_a_cancel_phrase_drops_the_utterance(plugin, lang, utterance):
    utterances, context = plugin.transform([utterance], {"lang": lang})
    assert utterances == []
    assert context["canceled"] is True
