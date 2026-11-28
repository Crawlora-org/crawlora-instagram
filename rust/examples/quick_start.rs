use crawlora_instagram::{Client, InstagramProfileParams, ModelInstagramProfileResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .instagram
        .profile(InstagramProfileParams {
            username: Some("instagram".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelInstagramProfileResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
