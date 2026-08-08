using Enterprise.Api.Models;
using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Mvc;

namespace Enterprise.Api.Controllers
{
    [Route("api/chat")]
    [ApiController]
    public class ChatController : ControllerBase
    {
        private readonly HttpClient _httpClient;

        public ChatController(HttpClient httpClient)
        {
            _httpClient = httpClient;
        }

        [HttpPost]
        public async Task<IActionResult> Chat(ChatRequest request)
        {
            var response = await _httpClient.PostAsJsonAsync(
            "http://127.0.0.1:8000/chat",
            request);
            if (!response.IsSuccessStatusCode)
            {
                return StatusCode((int)response.StatusCode);
            }

            var result = await response.Content.ReadFromJsonAsync<ChatResponse>();

            return Ok(result);
        }
    }
}
